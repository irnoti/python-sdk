"""Contract test: every operation of the API reference must reach the right HTTP method and path (sync and asyncio)."""
import asyncio
import json
from pathlib import Path

import httpx
import pytest

from irnoti import AsyncIrnoti, Irnoti

OPS = json.loads((Path(__file__).parent / "operations.json").read_text())


def _expected(op):
    path = op["path"]
    for i in range(len(op["pathParams"])):
        start = path.index("{")
        path = path[:start] + f"id{i}" + path[path.index("}") + 1:]
    return "/v1" + path


def _args(op):
    return [f"id{i}" for i in range(len(op["pathParams"]))]


def _kwargs(op):
    return {name: None for name in op["required"]}  # None is dropped from the request; the call only has to be well-formed


def test_catalogue_is_not_empty_and_unique():
    assert len(OPS) > 100
    assert len({(o["prop"], o["name"]) for o in OPS}) == len(OPS)


@pytest.mark.parametrize("op", OPS, ids=lambda o: f'{o["prop"]}.{o["name"]}')
def test_sync_route(op):
    seen = []

    def handler(req):
        seen.append((req.method, req.url.path))
        return httpx.Response(200, json={})

    api = Irnoti("irn_test_x", http_client=httpx.Client(transport=httpx.MockTransport(handler)))
    getattr(getattr(api, op["prop"]), op["name"])(*_args(op), **_kwargs(op))
    assert seen == [(op["method"], _expected(op))]


def test_async_routes():
    async def run():
        seen = []

        def handler(req):
            seen.append((req.method, req.url.path))
            return httpx.Response(200, json={})

        async with AsyncIrnoti("irn_test_x", http_client=httpx.AsyncClient(transport=httpx.MockTransport(handler))) as api:
            want = []
            for op in OPS:
                await getattr(getattr(api, op["prop"]), op["name"])(*_args(op), **_kwargs(op))
                want.append((op["method"], _expected(op)))
        assert seen == want

    asyncio.run(run())
