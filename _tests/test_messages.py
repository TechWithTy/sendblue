from __future__ import annotations

import pytest

from backend.app.core.third_party_integrations.sendblue.api import messages


@pytest.mark.asyncio
async def test_send_message(dummy_client_factory):
    routes = {
        ("POST", "/send-message"): {
            "message_handle": "msg_123",
            "number": "+15551230000",
            "content": "hi",
            "status": "QUEUED",
            "is_outbound": True,
        }
    }
    client = dummy_client_factory(routes)

    msg = await messages.send_message(client, data={"number": "+15551230000", "content": "hi"})
    assert msg.message_handle == "msg_123"
    assert msg.status == "QUEUED"


@pytest.mark.asyncio
async def test_get_message_status(dummy_client_factory):
    routes = {
        ("GET", "/status"): {
            "message_handle": "msg_123",
            "status": "SENT",
            "number": "+15551230000",
        }
    }
    client = dummy_client_factory(routes)

    msg = await messages.get_message_status(client, handle="msg_123")
    assert msg.message_handle == "msg_123"
    assert msg.status == "SENT"


@pytest.mark.asyncio
async def test_list_messages(dummy_client_factory):
    routes = {
        ("GET", "/v2/messages"): {
            "data": [
                {"message_handle": "msg_1", "status": "SENT", "number": "+1"},
                {"message_handle": "msg_2", "status": "QUEUED", "number": "+2"},
            ],
            "pagination": {"hasMore": True, "limit": 2, "offset": 0, "total": 10},
            "status": "OK",
        }
    }
    client = dummy_client_factory(routes)

    resp = await messages.list_messages(client, params={"limit": 2})
    assert resp.status == "OK"
    assert len(resp.data) == 2
    assert resp.pagination and resp.pagination.has_more is True


@pytest.mark.asyncio
async def test_retrieve_message(dummy_client_factory):
    routes = {
        ("GET", "/v2/messages/msg_1"): {
            "data": {"message_handle": "msg_1", "status": "SENT", "number": "+1"},
            "status": "OK",
        }
    }
    client = dummy_client_factory(routes)

    resp = await messages.retrieve_message(client, message_id="msg_1")
    assert resp.status == "OK"
    assert resp.data.message_handle == "msg_1"
