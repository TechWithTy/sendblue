from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, HttpUrl, AliasChoices, ConfigDict


class Message(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    account_email: Optional[str] = Field(
        default=None, validation_alias=AliasChoices("accountEmail", "account_email")
    )
    content: Optional[str] = None
    date_sent: Optional[datetime] = Field(
        default=None, validation_alias=AliasChoices("date_sent", "dateCreated", "date_created")
    )
    date_updated: Optional[datetime] = Field(
        default=None, validation_alias=AliasChoices("date_updated", "dateUpdated", "date_updated")
    )
    error_code: Optional[int] = None
    error_detail: Optional[str] = None
    error_message: Optional[str] = None
    error_reason: Optional[str] = None
    from_number: Optional[str] = None
    group_display_name: Optional[str] = None
    group_id: Optional[str] = None
    is_outbound: Optional[bool] = None
    media_url: Optional[HttpUrl] = None
    message_handle: Optional[str] = None
    message_type: Optional[str] = None
    number: Optional[str] = None
    opted_out: Optional[bool] = None
    participants: List[str] = Field(default_factory=list)
    plan: Optional[str] = None
    send_style: Optional[str] = None
    sendblue_number: Optional[str] = None
    service: Optional[str] = None
    status: Optional[str] = None
    to_number: Optional[str] = None
    was_downgraded: Optional[bool] = None


class Pagination(BaseModel):
    has_more: Optional[bool] = Field(default=None, validation_alias=AliasChoices("hasMore", "has_more"))
    limit: Optional[int] = None
    offset: Optional[int] = None
    total: Optional[int] = None


class MessagesListResponse(BaseModel):
    data: List[Message]
    pagination: Optional[Pagination] = None
    status: Optional[str] = None


class SingleMessageResponse(BaseModel):
    data: Message
    status: Optional[str] = None


# Contacts


class Contact(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: Optional[str] = None
    first_name: Optional[str] = Field(default=None, validation_alias=AliasChoices("firstName", "first_name"))
    last_name: Optional[str] = Field(default=None, validation_alias=AliasChoices("lastName", "last_name"))
    number: Optional[str] = None
    email: Optional[str] = None
    opted_out: Optional[bool] = Field(default=None, validation_alias=AliasChoices("optedOut", "opted_out"))
    groups: List[str] = Field(default_factory=list)
    date_created: Optional[datetime] = Field(default=None, validation_alias=AliasChoices("dateCreated", "date_created"))
    date_updated: Optional[datetime] = Field(default=None, validation_alias=AliasChoices("dateUpdated", "date_updated"))


class ContactsListResponse(BaseModel):
    data: List[Contact]
    pagination: Optional[Pagination] = None
    status: Optional[str] = None


class CountResponse(BaseModel):
    count: int
    status: Optional[str] = None


class VerifyContactResponse(BaseModel):
    valid: bool
    normalized_number: Optional[str] = Field(default=None, validation_alias=AliasChoices("normalizedNumber", "normalized_number"))
    status: Optional[str] = None


# Groups


class Group(BaseModel):
    id: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    member_count: Optional[int] = Field(default=None, validation_alias=AliasChoices("memberCount", "member_count"))
    date_created: Optional[datetime] = Field(default=None, validation_alias=AliasChoices("dateCreated", "date_created"))
    date_updated: Optional[datetime] = Field(default=None, validation_alias=AliasChoices("dateUpdated", "date_updated"))


# Lookups


class LookupNumberResponse(BaseModel):
    number: str
    is_imessage_capable: Optional[bool] = Field(default=None, validation_alias=AliasChoices("isImessageCapable", "is_imessage_capable"))
    is_sms_capable: Optional[bool] = Field(default=None, validation_alias=AliasChoices("isSmsCapable", "is_sms_capable"))
    carrier: Optional[str] = None
    country: Optional[str] = None
    status: Optional[str] = None


# Media Objects


class MediaUploadResponse(BaseModel):
    media_id: Optional[str] = Field(default=None, validation_alias=AliasChoices("mediaId", "media_id"))
    media_url: Optional[HttpUrl] = Field(default=None, validation_alias=AliasChoices("mediaUrl", "media_url"))
    status: Optional[str] = None


# Typing Indicators


class TypingIndicatorResponse(BaseModel):
    status: Optional[str] = None
