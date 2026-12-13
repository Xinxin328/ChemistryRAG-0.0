"""Bench 的模型后端。执行器通过统一的消息和工具调用协议使用后端。"""

from dataclasses import dataclass
import json
import os
from pathlib import Path
from typing import Protocol
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class BackendError(RuntimeError):
    """模型服务调用失败，错误内容可写入评测记录。"""


@dataclass(frozen=True)
class ModelTurn:
    """一次生成的助手消息及服务端返回的用量和结束原因。"""

    message: dict
    finish_reason: str
    usage: dict
    model: str


class Backend(Protocol):
    """后端接收 Chat Completions 形状的历史消息和工具定义，返回统一的 ModelTurn。"""

    name: str
    model: str

    def complete(self, messages: list[dict], tools: list[dict]) -> ModelTurn:
        """生成下一条助手消息，保留 tool_calls 和各调用的关联 ID。"""


class _NoRedirect(HTTPRedirectHandler):
    """拒绝模型端点重定向，避免凭据被转发到其他地址。"""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        """让 urllib 将重定向返回为 HTTP 错误。"""
        return None


class ChatCompletionsBackend:
    """调用支持 OpenAI 风格函数工具的模型端点。"""

    def __init__(self, name: str, model: str, base_url: str, api_key: str, *,
                 options: dict | None = None):
        """保存连接配置。API Key 仅在构造 HTTP 请求时使用。"""
        url = urlsplit(base_url)
        local_http = url.scheme == "http" and url.hostname in {"localhost", "127.0.0.1", "::1"}
        if (not (url.scheme == "https" or local_http) or not url.hostname
                or url.username or url.password or url.query or url.fragment):
            raise ValueError("模型地址须为 HTTPS，或使用本机 HTTP 服务。")
        self.name = name
        self.model = model
        self._url = base_url.rstrip("/") + "/chat/completions"
        self._key = api_key
        self._options = options or {}
        self._opener = build_opener(_NoRedirect())

    def complete(self, messages: list[dict], tools: list[dict]) -> ModelTurn:
        """请求非流式生成，由执行器处理工具调用并回传结果。"""
        payload = {
            "model": self.model, "messages": messages, "temperature": 0,
            "max_tokens": 4096, **self._options,
        }
        if tools:
            payload.update(tools=tools, tool_choice="auto")
        headers = {"Content-Type": "application/json"}
        if self._key:
            headers["Authorization"] = f"Bearer {self._key}"
        request = Request(
            self._url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers=headers, method="POST",
        )
        try:
            with self._opener.open(request, timeout=60) as response:
                body = json.load(response)
        except HTTPError as error:
            error.close()
            raise BackendError(f"{self.name} 返回 HTTP {error.code}。") from None
        except (URLError, TimeoutError, OSError):
            raise BackendError(f"连接 {self.name} 的模型端点失败或超时。") from None
        except (UnicodeError, ValueError):
            raise BackendError(f"{self.name} 返回了无效的 JSON。") from None

        try:
            choice = body["choices"][0]
            message = choice["message"]
            if message["role"] != "assistant":
                raise ValueError
        except (KeyError, IndexError, TypeError, ValueError):
            raise BackendError(f"{self.name} 响应缺少有效的助手消息。") from None
        # 回传协议需要调用 ID。供应商附加的索引和推理字段无需写入评测记录。
        assistant = {"role": "assistant", "content": message.get("content")}
        if message.get("tool_calls"):
            try:
                assistant["tool_calls"] = [
                    {"id": call["id"], "type": call["type"], "function": {
                        "name": call["function"]["name"], "arguments": call["function"]["arguments"],
                    }}
                    for call in message["tool_calls"]
                ]
            except (KeyError, TypeError):
                raise BackendError(f"{self.name} 响应中的工具调用格式无效。") from None
        return ModelTurn(assistant, choice.get("finish_reason") or "",
                         body.get("usage") or {}, body.get("model") or self.model)


def _read_key_file(path: Path) -> dict[str, str]:
    """读取本地 NAME=VALUE 配置，包括项目现有的 api= 写法。"""
    if not path.is_file():
        return {}
    settings = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip().removeprefix("export ")
        name, separator, value = line.partition("=")
        if not separator or line.startswith("#"):
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
            value = value[1:-1]
        settings[name.strip().upper()] = value
    return settings


def create_backend(name: str, *, model: str | None, key_file: Path) -> Backend:
    """按 CLI 选择构造后端。不同供应商使用各自的凭据配置。"""
    settings = _read_key_file(key_file)
    if name == "deepseek":
        key = os.environ.get("DEEPSEEK_API_KEY") or settings.get("DEEPSEEK_API_KEY") or settings.get("API")
        if not key:
            raise ValueError("请在 key.env 设置 api 或 DEEPSEEK_API_KEY。")
        return ChatCompletionsBackend(
            name, model or "deepseek-flash", "https://api.deepseek.com", key,
            options={"thinking": {"type": "disabled"}},
        )
    if name == "openai-compatible":
        base_url = os.environ.get("BENCH_API_BASE") or settings.get("BENCH_API_BASE")
        model = model or os.environ.get("BENCH_MODEL") or settings.get("BENCH_MODEL")
        key = os.environ.get("BENCH_API_KEY") or settings.get("BENCH_API_KEY") or ""
        if not base_url or not model:
            raise ValueError("请设置 BENCH_API_BASE，并通过 BENCH_MODEL 或 --model 指定模型。")
        return ChatCompletionsBackend(name, model, base_url, key)
    raise ValueError(f"未知模型后端 {name}。")
