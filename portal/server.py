import sys, json, threading, tempfile, logging
from contextlib import closing
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bench.tools.pdf_ingest import PdfIngestion, psycopg2, db_url

HOST = "127.0.0.1:8765"
lock = threading.Lock()


sys.path.insert(0, str(ROOT / 'portal'))
import flow


def trace(c, args):
    # Only explicit chunk_ids establish provenance. Page overlap is insufficient.
    c.execute("select to_regclass('kb_document_heads')")
    has_history = c.fetchone()[0] is not None
    revision = "h.snapshot_id" if has_history else "null::bigint"
    history_join = "left join kb_document_heads h using(doc_id)" if has_history else ""
    c.execute(f"""with links as (
        select a.card_id, b.chunk_id from cards a join chunks b
        on a.doc_id=b.doc_id and (a.payload->'chunk_ids') ? b.chunk_id
        where a.card_id=%s or b.chunk_id=%s
    ), records as (
        select b.doc_id, b.chunk_id id, 'chunk' kind, b.text, b.pdf_pages pages,
               b.segment_ids segments, v.embedding::text vec
        from chunks b left join chunk_vectors v using(chunk_id)
        where b.chunk_id=%s or b.chunk_id in (select chunk_id from links)
        union all
        select a.doc_id, a.card_id, a.card_type, a.text, array[a.page], null, v.embedding::text
        from cards a left join card_vectors v using(card_id)
        where a.card_id=%s or a.card_id in (select card_id from links)
    )
    select r.*, {revision} from records r {history_join}
    order by kind='chunk' desc,id""", (args.get('id',''),)*4)
    return dict(records=[dict(doc=d,id=i,kind=k,text=t,pages=p,segments=s,
                              vector=json.loads(v) if v else [],snapshot=h)
                         for d,i,k,t,p,s,v,h in c.fetchall()])


def query(path, args):
    if path == '/job':
        state = flow.job.copy()
        return state if state.get('id') == args.get('id','') else dict(error='任务已过期，请重新检索')
    with closing(psycopg2.connect(db_url(), connect_timeout=5)) as conn, conn.cursor() as c:
        if path == '/example':
            return flow.example(c)
        if path == "/stats":
            c.execute("""select doc_id,path from originals order by doc_id""")
            docs = {}
            for key, path in c.fetchall():
                p = Path(path)
                docs[key] = (key[7:].replace('_',' ') if key.startswith('manual_') else
                             p.parent.name if p.name == 'paper.pdf' else key if p.name=='source.pdf' else p.stem)
            c.execute("""select (select count(*) from cards),(select count(*) from chunks),
                (select count(*) from card_vectors),(select count(*) from chunk_vectors),
                (select count(*) from entities),(select count(*) from edges)""")
            return dict(docs=docs, counts=c.fetchone())
        if path == '/trace':
            return trace(c, args)
        terms = args.get('q','')[:300].split()
        if not terms:
            return dict(rows=[],terms=[])
        conditions = ['(%s = %s or doc_id = %s)', '(%s = %s or kind = %s)']
        params = []
        for field in ('doc','kind'):
            value = args.get(field,'')
            params.extend([value,'',value])
        match = ' and '.join(['strpos(lower(body),lower(%s))>0'] * len(terms))
        offset = min(100000,max(0,int(args.get('offset','0'))))
        c.execute("""with scoped as (
            select doc_id,card_type kind,page::text pg,text body,card_id id from cards
            union all select doc_id,'chunk',array_to_string(pdf_pages,', '),text,chunk_id from chunks
            ), checked as (
                select *, (""" + match + """) as hit from scoped where """ + ' and '.join(conditions) + """
            ), totals as (
                select kind,count(*) as available,count(*) filter(where hit) as hits
                from checked group by kind
            ), page as (
                select doc_id,kind,pg,body,id,count(*) over() as total
                from checked where hit order by length(body),id limit 10 offset %s
            )
            select (select json_object_agg(kind,json_build_array(available,hits)) from totals),
                   (select json_agg(json_build_array(doc_id,kind,pg,body,id,total)
                                    order by length(body),id) from page)""", terms+params+[offset])
        counts, rows = c.fetchone()
        return dict(rows=rows or [], terms=terms, counts=counts or {})


class Handler(BaseHTTPRequestHandler):
    def respond(self, data, status=200):
        html = isinstance(data,bytes)
        body = data if html else json.dumps(data).encode()
        self.send_response(status)
        self.send_header('Content-Type', ('text/html' if html else 'application/json')+'; charset=utf-8')
        self.send_header('Content-Length',str(len(body)))
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlsplit(self.path)
        if self.headers.get('Host') != HOST or url.path not in ('/','/stats','/search','/trace','/example','/job'):
            return self.send_error(404)
        try:
            self.respond(Path(__file__).with_name('index.html').read_bytes() if url.path=='/' else
                         query(url.path,{k:v[0] for k,v in parse_qs(url.query).items()}))
        except Exception:
            logging.exception('query')
            self.respond(dict(error='查询失败，请检查主库连接和服务日志'),500)

    def do_POST(self):
        if (self.path == '/hybrid' and self.headers.get('Host') == HOST and
                self.headers.get('Origin') == 'http://'+HOST and self.headers.get('Content-Type') == 'application/json'):
            try:
                size = int(self.headers.get('Content-Length', 0))
                if not 0 < size <= 4096:
                    raise ValueError()
                body = json.loads(self.rfile.read(size))
                q, doc = body['q'].strip(), body.get('doc', '')
                if not 0 < len(q) <= 300 or not isinstance(doc, str):
                    raise ValueError()
                return self.respond(flow.launch(q, doc))
            except (KeyError, ValueError, AttributeError, TypeError):
                return self.respond(dict(error='请输入有效问题'), 400)
        if (self.path!='/upload' or self.headers.get('Host')!=HOST or
            self.headers.get('Origin')!='http://'+HOST or self.headers.get('Content-Type')!='application/pdf'):
            return self.send_error(403)
        if not lock.acquire(False):
            return self.respond(dict(error='已有文件正在入库，请稍后再试'),409)
        try:
            size = int(self.headers.get('Content-Length',0))
            if not 5 <= size <= 200*1024**2:
                return self.respond(dict(error='请选择 200 MB 以内的 PDF'),400)
            from urllib.parse import unquote
            meta=json.loads(unquote(self.headers['X-Meta']))
            if meta['kind'] not in ('manual','paper'):
                raise ValueError()
            cache = ROOT / '.cache'
            cache.mkdir(exist_ok=True)
            with tempfile.TemporaryDirectory(dir=cache) as folder, closing(PdfIngestion(database_url=db_url())) as tool:
                pdf=Path(folder)/'upload.pdf'
                data=self.rfile.read(size)
                if len(data)!=size or not data.startswith(b'%PDF-'):
                    return self.respond(dict(error='PDF 文件无效或不完整'),400)
                pdf.write_bytes(data)
                result=tool.ingest_pdf(pdf, **{k:meta.get(k) or None for k in ('kind','title','software','version')})
                with closing(psycopg2.connect(db_url())) as conn, conn.cursor() as c:
                    c.execute("""select chunk_id from chunks where doc_id=%s
                                 union all select card_id from cards where doc_id=%s limit 1""",
                              (result['doc_id'],)*2)
                    first = c.fetchone()
                self.respond(dict(example=first[0] if first else None,
                                  **{k:result[k] for k in ('doc_id','action','cards','chunks','snapshot_id')}))
        except Exception:
            logging.exception('upload')
            self.respond(dict(error='入库失败，请检查 PDF 文本层、手册目录及版本信息，详情见服务日志'),400)
        finally:
            lock.release()


if __name__ == '__main__':
    print('http://'+HOST,flush=True)
    ThreadingHTTPServer(('127.0.0.1',8765), Handler).serve_forever()
