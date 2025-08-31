from __future__ import annotations

from typing import Any, Dict

from ..client import SendblueClient
from ._models import MediaUploadResponse


async def upload_media(client: SendblueClient, *, data: Dict[str, Any]) -> MediaUploadResponse:
    """Upload a media object.

    POST /v2/media
    Note: If binary upload is required, extend SendblueClient to support multipart/form-data.
    """
    return await client.request(
        "POST",
        "/v2/media",
        json=data,
        response_model=MediaUploadResponse,
    )
