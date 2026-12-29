import asyncio
import hashlib
import hmac
import json
import time
from datetime import datetime, timezone

import httpx
import pytest

from irnoti import AsyncIrnoti, Irnoti, IrnotiApiError, parse_webhook, verify_webhook


def make(replies=None, **kw):
    """A client whose transport answers from ``replies`` (Response or Exception) and records requests."""
    calls = []
    queue = list(replies or [])

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(req)
        r = queue.pop(0) if queue else httpx.Response(200, json={})
        if isinstance(r, Exception):
            raise r
        return r

    api = Irnoti("irn_test_k", base_url="https://irnoti.test/", http_client=httpx.Client(transport=httpx.MockTransport(handler)), **kw)
    return api, calls


def test_send_builds_request():
    api, calls = make([httpx.Response(201, json={"batchId": "1", "count": 2, "totalPrice": "1960", "replayed": False})])
    r = api.sms.send(to=["0912"], text="hi", group_ids=["12"], idempotency_key="k1",
                     scheduled_at=datetime(2026, 10, 20, 9, tzinfo=timezone.utc))
    assert r["totalPrice"] == "1960"
    req = calls[0]
    assert str(req.url) == "https://irnoti.test/v1/sms/send"
    assert req.headers["authorization"] == "Bearer irn_test_k"
    assert req.headers["idempotency-key"] == "k1"
    assert json.loads(req.content) == {"to": ["0912"], "groupIds": ["12"], "text": "hi", "scheduledAt": "2026-10-20T09:00:00+00:00"}


def test_get_params_go_to_the_query_and_path_is_encoded():
    api, calls = make()
    api.sms.list_messages(take=5, before="a b")
    assert calls[0].url.query == b"take=5&before=a+b"
    api.sms.get_message("x/y")
    assert calls[1].url.raw_path == b"/v1/sms/messages/x%2Fy"


def test_python_keywords_are_escaped_but_sent_with_their_api_name():
    api, calls = make()
    api.email.send(from_="a@b.c", to="d@e.f", subject="s", text="t")
    assert json.loads(calls[0].content)["from"] == "a@b.c"


def test_idempotency_key_makes_a_send_retryable():
    api, calls = make([httpx.Response(503, json={"message": "boom"}), httpx.Response(200, json={"batchId": "9"})])
    assert api.sms.send(to="0912", text="x", idempotency_key="k1")["batchId"] == "9"
    assert len(calls) == 2
    assert calls[1].headers["idempotency-key"] == "k1"
    assert b"idempotency" not in calls[0].content.lower()


def test_sends_without_a_key_are_never_retried():
    api, calls = make([httpx.Response(503, json={"message": "boom"}), httpx.Response(200, json={})])
    with pytest.raises(IrnotiApiError) as e:
        api.sms.send(to="0912", text="x")
    assert e.value.is_server_error
    assert len(calls) == 1


def test_get_retries_on_network_errors():
    api, calls = make([httpx.ConnectError("down"), httpx.Response(200, json={"balance": "5"})])
    assert api.wallet.get() == {"balance": "5"}
    assert len(calls) == 2


def test_error_mapping():
    api, _ = make([httpx.Response(422, json={"code": "invalid_recipients", "message": ["bad number"], "details": ["0912"]})])
    with pytest.raises(IrnotiApiError) as e:
        api.sms.send(to="0912", text="x")
    err = e.value
    assert (err.status, err.code, err.message, err.details) == (422, "invalid_recipients", "bad number", ["0912"])
    assert err.is_validation_error and err.is_invalid_recipients
    api, _ = make([httpx.Response(402)])
    with pytest.raises(IrnotiApiError) as e:
        api.sms.send(to="1", text="x")
    assert e.value.is_insufficient_balance


def test_multipart_upload():
    api, calls = make([httpx.Response(200, json={"added": 1})])
    api.phonebook.import_contacts("12", file=("c.csv", b"0912,Ali"))
    req = calls[0]
    assert req.headers["content-type"].startswith("multipart/form-data")
    assert b'filename="c.csv"' in req.content and b"0912,Ali" in req.content


def test_non_json_answers_come_back_as_text_or_bytes():
    api, _ = make([httpx.Response(200, text="a,b\n1,2", headers={"content-type": "text/csv"})])
    assert api.email.outbound_csv() == "a,b\n1,2"
    api, _ = make([httpx.Response(200, content=b"\x01\x02", headers={"content-type": "audio/mpeg"})])
    assert api.tts.say_post(text="hi") == b"\x01\x02"


def test_with_api_key_and_raw_request():
    api, calls = make()
    other = api.with_api_key("irn_live_other")
    assert other is not api
    api.request("post", "/future/thing", body={"a": 1})
    assert calls[0].url.path == "/v1/future/thing" and json.loads(calls[0].content) == {"a": 1}


def test_api_key_is_required():
    with pytest.raises(ValueError):
        Irnoti("")


def test_async_client():
    async def run():
        seen = []

        def handler(req):
            seen.append(req)
            return httpx.Response(200, json={"balance": "7"})

        async with AsyncIrnoti("irn_test_k", http_client=httpx.AsyncClient(transport=httpx.MockTransport(handler))) as api:
            assert await api.wallet.get() == {"balance": "7"}
            assert api.with_api_key("irn_test_z") is not api
        assert seen[0].headers["authorization"] == "Bearer irn_test_k"

    asyncio.run(run())


SECRET = "whsec_test"


def sign(body: str, t=None) -> str:
    t = int(time.time()) if t is None else t
    return f"t={t},v1=" + hmac.new(SECRET.encode(), f"{t}.{body}".encode(), hashlib.sha256).hexdigest()


def test_webhook_verification():
    body = json.dumps({"id": "e1", "event": "message.delivered", "createdAt": "now", "data": {}})
    assert verify_webhook(body, sign(body), SECRET)
    assert not verify_webhook(body + " ", sign(body), SECRET)
    assert not verify_webhook(body, sign(body, 1), SECRET)
    assert not verify_webhook(body, "garbage", SECRET)
    assert parse_webhook(body, sign(body), SECRET)["event"] == "message.delivered"
    with pytest.raises(ValueError):
        parse_webhook(body, "garbage", SECRET)


def test_a_short_429_is_waited_out_even_for_a_send_without_a_key():
    api, calls = make([httpx.Response(429, headers={"Retry-After": "0"}, json={}), httpx.Response(200, json={"batchId": "9"})])
    assert api.sms.send(to="0912", text="x")["batchId"] == "9"
    assert len(calls) == 2


def test_a_429_asking_for_a_long_wait_is_returned_at_once():
    api, calls = make([httpx.Response(429, headers={"Retry-After": "3600"}, json={}), httpx.Response(200, json={})])
    with pytest.raises(IrnotiApiError) as e:
        api.wallet.get()
    assert e.value.status == 429
    assert len(calls) == 1


def test_a_key_does_not_make_an_endpoint_that_ignores_it_retryable():
    from irnoti._core import retryable

    assert retryable("POST", "https://api.irnoti.com/v1/sms/send", {"Idempotency-Key": "k1"})
    assert not retryable("POST", "https://api.irnoti.com/v1/phonebook/groups", {"Idempotency-Key": "k1"})
