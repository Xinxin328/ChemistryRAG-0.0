import json
import logging
import sys
import threading
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CU = 'doc_38e96b262144'
MANUAL = 'manual_lammps_30Sep2026_update1'
service = None
job = {}
guard = threading.Lock()


def run(q, doc, update):
    global service
    start = time.monotonic()
    info, details = {}, {}
    if service is None:
        sys.path.insert(0, str(ROOT / 'scripts/db'))
        from retrieval_service import RetrievalService
        service = RetrievalService(root=ROOT)
    update('识别问题与来源')
    ready = time.monotonic()

    def observe(event, *args):
        if event == 'recall':
            update('BM25 与向量召回')
        elif event in ('vector', 'card'):
            query_vector, hits = args
            if not hits:
                return
            cursor = service.kb.cur
            cursor.execute(
                """select chunk_id, doc_id, left(text,320), embedding::text
                   from chunks join chunk_vectors using(chunk_id) where chunk_id=any(%s)"""
                if event == 'vector' else
                """select card_id, doc_id, left(text,320), embedding::text
                   from cards join card_vectors using(card_id) where card_id=any(%s)""",
                ([ref for ref, _ in hits],))
            records = {ref: dict(id=ref, doc=doc_id, text=text, vector=json.loads(vec))
                       for ref, doc_id, text, vec in cursor.fetchall()}
            info.setdefault('comparisons', {})[event] = dict(
                query=query_vector,
                hits=[dict(**records[ref], distance=distance) for ref, distance in hits])
        elif event == 'fusion':
            res = args[0]
            info.update(counts=res['candidates'], pool=len(res['results']),
                        dropped=len(res['deduplicated']))
        elif event in ('manual', 'rerank'):
            info.update(scored=args[0], manual=event == 'manual')
            update('BGE 重排 · %s 条候选' % args[0])
        elif event == 'scores':
            for item, score in zip(*args):
                details[item.get('card_id') or item.get('chunk_id')] = dict(
                    score=round(float(score), 5), ranks=item.get('ranks', {}),
                    rrf=item.get('rrf_score'))

    data = service.search(q, doc=doc or None, observe=observe)
    rows = []
    for item in data['results']:
        ref = item['card_id'] or item['chunk_id']
        rows.append(dict(id=ref, doc=item['doc_id'], kind=item['kind'],
                         pages=item['pdf_pages'], text=item['text'], **details.get(ref, {})))
    return dict(q=q, doc=doc, rows=rows, route=data['route']['mode'],
                ms=round((time.monotonic()-ready)*1000), load=round((ready-start)*1000), **info)


def launch(q, doc):
    global job
    with guard:
        if job.get('pending'):
            return dict(error='已有混合检索正在运行，请稍后再试')
        state = dict(id=uuid.uuid4().hex, pending=True, stage='准备本地模型和索引')
        job = state

    def work():
        global service
        try:
            result = run(q, doc, lambda stage: state.update(stage=stage))
            state.update(result=result, pending=False)
        except (Exception, SystemExit):
            logging.exception('hybrid retrieval')
            service = None
            state.update(error='混合检索失败，请检查本地模型和数据库。仍可使用快速检索。', pending=False)
    threading.Thread(target=work, daemon=True).start()
    return dict(id=state['id'])


def example(c):
    samples = {}
    c.execute("""select distinct on (card_type) card_type,doc_id,card_id,page,left(text,500)
        from cards where (doc_id=%s and card_type='table_row')
        or (doc_id=%s and card_id='lammps_30Sep2026_update1_units')
        or (card_type='formula' and payload ? 'oxr_block_idx')
        or (card_type='method_paragraph' and length(text)>350)
        order by card_type,card_id""", (CU, MANUAL))
    for kind, doc, ref, page, body in c.fetchall():
        samples[kind] = dict(doc=doc, id=ref, page=page, text=body)
    c.execute("""select chunk_id,pdf_pages,left(text,450) from chunks
                 where doc_id=%s order by (3=any(pdf_pages)) desc,chunk_id limit 1""", (CU,))
    for ref, pages, body in c.fetchall():
        samples['chunk'] = dict(id=ref, doc=CU, page=pages, text=body)
    md = ROOT / '.cache/bench/oxr' / CU / 'document.md'
    if md.is_file():
        raw = md.read_text(encoding='utf-8')
        pos = raw.find('<table>')
        if pos >= 0:
            samples['html'] = raw[pos:pos+450]
    path = Path(__file__).with_name('examples.json')
    return dict(samples=samples, demos=json.loads(path.read_text(encoding='utf-8')) if path.exists() else [])


if __name__ == '__main__':
    demos = [run('论文中铜的 lattice constant 随温度如何变化？', CU, print),
             run('LAMMPS units 命令有哪些单位制？', MANUAL, print)]
    for demo in demos:
        print(demo['route'], demo.get('counts'), demo['rows'][0]['id'])
    Path(__file__).with_name('examples.json').write_text(json.dumps(demos, ensure_ascii=False), encoding='utf-8')
