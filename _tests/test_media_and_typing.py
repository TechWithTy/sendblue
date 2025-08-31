from __future__ import annotations

import pytest

from backend.app.core.third_party_integrations.sendblue.api import media_objects, typing_indicators


@pytest.mark.asyncio
async def test_upload_media(dummy_client_factory):
    routes = {
        ("POST", "/v2/media"): {
            "mediaId": "med_1",
            "mediaUrl": "https://cdn.sendblue.co/media/med_1.jpg",
            "status": "OK",
        }
    }
    client = dummy_client_factory(routes)

    resp = await media_objects.upload_media(client, data={"url": "https://example.com/img.jpg"})
    assert resp.media_id == "med_1"
    assert str(resp.media_url).endswith("med_1.jpg")


@pytest.mark.asyncio
async def test_send_typing_indicator(dummy_client_factory):
    routes = {("POST", "/v2/typing"): {"status": "OK"}}
    client = dummy_client_factory(routes)

    resp = await typing_indicators.send_typing_indicator(client, data={"number": "+1555"})
    assert resp.status == "OK"
