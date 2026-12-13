"""多轮 Bench 执行器，连接题目适配器和模型后端。"""

import argparse
import json
from pathlib import Path
import sys
import tempfile

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bench.adapters import DEFAULT_CASE_ID as CASE_ID, get_adapter
from bench.adapters.base import BenchmarkAdapter
from bench.backends import Backend, BackendError, create_backend
from bench.tools.runtime import PROJECT_ROOT


RUNS = PROJECT_ROOT / ".cache/bench/agent_runs"
MAX_TOOL_CALLS = 30


def _json(value) -> str:
    """用可读的原始字符序列化消息、产物和评测结果。"""
    return json.dumps(value, ensure_ascii=False, allow_nan=False)


def _invoke_tool(adapter: BenchmarkAdapter, call: dict) -> dict:
    """解析模型给出的参数，分派已登记的工具，并把可修正错误返回给模型。"""
    function = call["function"]
    name = function["name"]
    if call["type"] != "function" or not isinstance(name, str) or name not in adapter.tool_handlers:
        return {"ok": False, "error": "工具不在当前题目开放的函数表中。"}
    try:
        args = json.loads(function["arguments"])
        if not isinstance(args, dict):
            raise ValueError("工具参数须为 JSON 对象。")
        return {"ok": True, **adapter.tool_handlers[name](**args)}
    except (TypeError, ValueError, OSError, RuntimeError, OverflowError) as error:
        return {"ok": False, "error": str(error)[-2000:]}


def run_case(backend: Backend, case_id: str, *, use_rag: bool, max_turns: int) -> dict:
    """执行多轮模型与工具对话，保存逐轮记录、提交物和自动评分。"""
    adapter_type = get_adapter(case_id)
    prompt = adapter_type.load_prompt()
    RUNS.mkdir(parents=True, exist_ok=True)
    directory = Path(tempfile.mkdtemp(prefix=f"{case_id}-", dir=RUNS))
    trace = directory / "trace.jsonl"
    adapter = adapter_type(directory, use_rag=use_rag)
    messages = [{"role": "system", "content": adapter.system_prompt}, {"role": "user", "content": prompt}]
    report = {"case_id": case_id, "backend": backend.name, "requested_model": backend.model,
              "rag": use_rag, "run_dir": str(directory), "trace": str(trace),
              "turns": 0, "tool_calls": 0, "status": "turn_limit"}
    answer = None
    seen_call_ids = set()
    try:
        with trace.open("w", encoding="utf-8", buffering=1) as log:
            log.write(_json({"event": "start", **report, "messages": messages,
                             "tools": adapter.tool_definitions, "status": "running"}) + "\n")
            for turn in range(1, max_turns + 1):
                report["turns"] = turn
                reply = backend.complete(messages, adapter.tool_definitions)
                report["model"] = reply.model
                messages.append(reply.message)
                calls = reply.message.get("tool_calls") or []
                log.write(_json({"event": "assistant", "turn": turn, "message": reply.message,
                                 "finish_reason": reply.finish_reason, "usage": reply.usage}) + "\n")
                if calls:
                    if report["tool_calls"] + len(calls) > MAX_TOOL_CALLS:
                        report["status"] = "tool_limit"
                        break
                    for call in calls:
                        call_id = call.get("id")
                        if not isinstance(call_id, str) or not call_id or call_id in seen_call_ids:
                            raise BackendError("模型返回了空的或重复的工具调用 ID。")
                        seen_call_ids.add(call_id)
                        report["tool_calls"] += 1
                        result = _invoke_tool(adapter, call)
                        log.write(_json({"event": "tool", "turn": turn, "id": call_id,
                                         "name": call["function"]["name"], "result": result}) + "\n")
                        messages.append({"role": "tool", "tool_call_id": call_id, "content": _json(result)})
                    continue
                content = reply.message.get("content")
                try:
                    answer = adapter.parse_answer(content if isinstance(content, str) else "")
                except (ValueError, OverflowError) as error:
                    feedback = {"role": "user",
                                "content": f"提交格式无效：{error} 请按系统约定提交 JSON。仍可调用工具。"}
                    log.write(_json({"event": "format_feedback", "turn": turn, "message": feedback}) + "\n")
                    messages.append(feedback)
                    continue
                report["status"] = "answered"
                break
    except BackendError as error:
        report.update(status="backend_error", error=str(error))
    finally:
        adapter.close()

    if answer is not None:
        answer_path = directory / "answer.json"
        answer_path.write_text(_json(answer) + "\n", encoding="utf-8")
        report["answer"] = str(answer_path)
    report.update(adapter.judge(answer))
    (directory / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> int:
    """从命令行选择后端和题目，输出报告，自动检查全部通过时返回 0。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=("deepseek", "openai-compatible"), default="deepseek")
    parser.add_argument("--model", help="覆盖后端默认模型")
    parser.add_argument("--case", default=CASE_ID)
    parser.add_argument("--key-file", type=Path, default=PROJECT_ROOT / "key.env")
    parser.add_argument("--no-rag", action="store_true", help="关闭手册检索工具以运行无检索对照")
    parser.add_argument("--max-turns", type=int, default=16, help="模型生成轮数上限")
    args = parser.parse_args()
    if not 1 <= args.max_turns <= 30:
        parser.error("--max-turns 必须在 1 到 30 之间")
    try:
        backend = create_backend(args.backend, model=args.model, key_file=args.key_file)
        report = run_case(backend, args.case, use_rag=not args.no_rag, max_turns=args.max_turns)
    except (ValueError, OSError) as error:
        print(_json({"status": "error", "error": str(error)}))
        return 1
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["automatic_checks_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
