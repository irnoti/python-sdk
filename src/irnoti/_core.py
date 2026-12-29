"""Request building and answer parsing shared by the sync and async transports."""
from __future__ import annotations

import json
import re
from datetime import date, datetime
from typing import Any, BinaryIO, Dict, List, Mapping, NamedTuple, Optional, Sequence, Tuple, Union
from urllib.parse import quote

from .errors import IrnotiApiError

DEFAULT_BASE_URL = "https://api.irnoti.com"

Id = Union[str, int]
Json = Any
#: bytes / text / an open binary file, or ``(filename, data)`` / ``(filename, data, content_type)`` to name it.
FileInput = Union[bytes, str, BinaryIO, Tuple[str, Union[bytes, str, BinaryIO]], Tuple[str, Union[bytes, str, BinaryIO], str]]


class Op(NamedTuple):
    """Static description of one endpoint; produced by the generator."""

    method: str
    path: str  # with {placeholders}
    query: Tuple[str, ...] = ()
    files: Tuple[str, ...] = ()


class Prepared(NamedTuple):
    method: str
    url: str
    params: Optional[Dict[str, Any]]
    headers: Dict[str, str]
    json: Any
    data: Optional[Dict[str, str]]
    files: Optional[Dict[str, Tuple[str, Any, str]]]


def _wire(value: Any) -> Any:
    """Drop ``None`` (optional fields are omitted) and serialise datetimes."""
    if isinstance(value, dict):
        return {k: _wire(v) for k, v in value.items() if v is not None}
    if isinstance(value, (list, tuple)):
        return [_wire(v) for v in value]
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return value


def _file(name: str, value: Any) -> Tuple[str, Any, str]:
    if isinstance(value, tuple):
        fname, data, *rest = value
        return fname, data, rest[0] if rest else "application/octet-stream"
    return name, value, "application/octet-stream"


def prepare(base: str, api_key: str, op: Op, path_args: Sequence[Id], params: Optional[Mapping[str, Any]]) -> Prepared:
    it = iter(path_args)
    path = op.path
    while "{" in path:
        start = path.index("{")
        end = path.index("}", start)
        path = path[:start] + quote(str(next(it)), safe="") + path[end + 1:]
    query: Dict[str, Any] = {}
    body: Dict[str, Any] = {}
    files: Dict[str, Tuple[str, Any, str]] = {}
    headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}
    read_only = op.method in ("GET", "HEAD")
    for k, v in (params or {}).items():
        if v is None:
            continue
        if k == "idempotency_key" or k == "idempotencyKey":
            headers["Idempotency-Key"] = str(v)
        elif k in op.files:
            files[k] = _file(k, v)
        elif k in op.query or read_only:
            query[k] = _wire(v)
        else:
            body[k] = _wire(v)
    if files:
        form = {k: (json.dumps(v) if isinstance(v, (dict, list)) else str(v)) for k, v in body.items()}
        return Prepared(op.method, base + path, query or None, headers, None, form, files)
    send_body = op.method in ("POST", "PUT", "PATCH") or bool(body)
    return Prepared(op.method, base + path, query or None, headers, body if send_body else None, None, None)


# The only POST endpoints where the server deduplicates on Idempotency-Key.
_IDEMPOTENT = re.compile(r"/v1/(sms/(send|pattern|sos)|project-sms/(send|pattern)|email/send|botbuilder/bots/[^/]+/(send|otp)|number-banks/send|video/jobs)(\?.*)?$")

#: A 429 asking for a longer wait than this (seconds) is returned to the caller instead.
MAX_RETRY_AFTER = 10


def retryable(method: str, url: str, headers: Mapping[str, str]) -> bool:
    """Whether a call is safe to repeat after a network error or 5xx, when its outcome is unknown."""
    return method in ("GET", "HEAD") or ("Idempotency-Key" in headers and _IDEMPOTENT.search(url) is not None)


def retry_after(res: Any) -> Optional[int]:
    """Seconds to wait before resending a rate-limited request (it never ran), or ``None``."""
    value = res.headers.get("retry-after", "")
    if res.status_code != 429 or not value.isdigit() or int(value) > MAX_RETRY_AFTER:
        return None
    return int(value)


def parse(res: Any) -> Any:
    """Decode a successful answer (JSON, text or bytes) or raise :class:`IrnotiApiError`."""
    ctype = res.headers.get("content-type", "")
    if res.is_success:
        if not res.content:
            return None
        if "json" in ctype:
            try:
                return res.json()
            except ValueError:
                return res.text
        if ctype.startswith("text/"):
            return res.text
        return res.content
    try:
        data = res.json() if res.content else None
    except ValueError:
        data = None
    msg = data.get("message") if isinstance(data, dict) else None
    if isinstance(msg, list):
        msg = " ".join(map(str, msg))
    raise IrnotiApiError(
        msg or f"irnoti API error (HTTP {res.status_code})",
        res.status_code,
        str(data.get("code", "")) if isinstance(data, dict) else "",
        data.get("details") if isinstance(data, dict) else None,
    )
