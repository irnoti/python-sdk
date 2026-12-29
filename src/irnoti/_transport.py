from __future__ import annotations

import asyncio
import time
from typing import Any, Mapping, Optional, Sequence

import httpx

from ._core import DEFAULT_BASE_URL, Id, Op, _wire, parse, prepare, retry_after, retryable
from .errors import IrnotiApiError


def _check(api_key: str) -> None:
    if not api_key:
        raise ValueError("irnoti: api_key is required")


class Transport:
    """Synchronous transport. Use the typed resources on :class:`irnoti.Irnoti` instead of calling this directly."""

    def __init__(self, api_key: str, base_url: str = DEFAULT_BASE_URL, timeout: float = 15.0, retries: int = 1, client: Optional[httpx.Client] = None):
        _check(api_key)
        self._key = api_key
        self._base = base_url.rstrip("/") + "/v1"
        self._retries = retries
        self._owns = client is None
        self._http = client or httpx.Client(timeout=timeout)

    def close(self) -> None:
        if self._owns:
            self._http.close()

    def call(self, op: Op, path_args: Sequence[Id] = (), params: Optional[Mapping[str, Any]] = None) -> Any:
        p = prepare(self._base, self._key, op, path_args, params)
        return self._send(p.method, p.url, p.params, p.headers, p.json, p.data, p.files)

    def request(self, method: str, path: str, *, query: Optional[Mapping[str, Any]] = None, body: Any = None, headers: Optional[Mapping[str, str]] = None) -> Any:
        hdrs = {"Authorization": f"Bearer {self._key}", "Accept": "application/json", **(headers or {})}
        q = {k: _wire(v) for k, v in (query or {}).items() if v is not None}
        return self._send(method.upper(), self._base + path, q or None, hdrs, _wire(body) if body is not None else None, None, None)

    def _send(self, method: str, url: str, params: Any, headers: Any, json: Any, data: Any, files: Any) -> Any:
        repeatable = retryable(method, url, headers)
        attempts = 1 + self._retries
        last: Optional[Exception] = None
        for i in range(attempts):
            try:
                res = self._http.request(method, url, params=params, headers=headers, json=json, data=data, files=files)
            except httpx.TransportError as exc:
                if not repeatable:
                    raise
                last = exc
                continue
            wait = retry_after(res)
            if wait is not None and not files and i < attempts - 1:
                time.sleep(wait)
                continue
            if res.status_code >= 500 and repeatable and i < attempts - 1:
                continue
            return parse(res)
        assert last is not None
        raise last


class AsyncTransport:
    """Asyncio transport (httpx.AsyncClient)."""

    def __init__(self, api_key: str, base_url: str = DEFAULT_BASE_URL, timeout: float = 15.0, retries: int = 1, client: Optional[httpx.AsyncClient] = None):
        _check(api_key)
        self._key = api_key
        self._base = base_url.rstrip("/") + "/v1"
        self._retries = retries
        self._owns = client is None
        self._http = client or httpx.AsyncClient(timeout=timeout)

    async def aclose(self) -> None:
        if self._owns:
            await self._http.aclose()

    async def call(self, op: Op, path_args: Sequence[Id] = (), params: Optional[Mapping[str, Any]] = None) -> Any:
        p = prepare(self._base, self._key, op, path_args, params)
        return await self._send(p.method, p.url, p.params, p.headers, p.json, p.data, p.files)

    async def request(self, method: str, path: str, *, query: Optional[Mapping[str, Any]] = None, body: Any = None, headers: Optional[Mapping[str, str]] = None) -> Any:
        hdrs = {"Authorization": f"Bearer {self._key}", "Accept": "application/json", **(headers or {})}
        q = {k: _wire(v) for k, v in (query or {}).items() if v is not None}
        return await self._send(method.upper(), self._base + path, q or None, hdrs, _wire(body) if body is not None else None, None, None)

    async def _send(self, method: str, url: str, params: Any, headers: Any, json: Any, data: Any, files: Any) -> Any:
        repeatable = retryable(method, url, headers)
        attempts = 1 + self._retries
        last: Optional[Exception] = None
        for i in range(attempts):
            try:
                res = await self._http.request(method, url, params=params, headers=headers, json=json, data=data, files=files)
            except httpx.TransportError as exc:
                if not repeatable:
                    raise
                last = exc
                continue
            wait = retry_after(res)
            if wait is not None and not files and i < attempts - 1:
                await asyncio.sleep(wait)
                continue
            if res.status_code >= 500 and repeatable and i < attempts - 1:
                continue
            return parse(res)
        assert last is not None
        raise last


__all__ = ["Transport", "AsyncTransport", "IrnotiApiError"]
