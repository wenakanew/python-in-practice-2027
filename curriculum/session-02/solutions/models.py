"""Session 2 (SOLUTION) — Pydantic data models with strict input validation."""

from __future__ import annotations

import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator

SessionCategory = Literal["python", "backend", "ai", "challenge", "panel"]

TIME_PATTERN = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")


class SessionBase(BaseModel):
    """Shared fields for event sessions."""

    title: str = Field(..., min_length=3, max_length=120)
    category: SessionCategory
    start_time: str = Field(..., description="24-hour HH:MM format (EAT)")
    end_time: str = Field(..., description="24-hour HH:MM format (EAT)")
    duration_minutes: int = Field(..., ge=15, le=240)
    description: str = Field(..., min_length=5, max_length=500)
    capacity: int = Field(default=60, ge=1, le=500)

    @field_validator("title", "description")
    @classmethod
    def strip_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field cannot be blank or whitespace only.")
        return cleaned

    @field_validator("start_time", "end_time")
    @classmethod
    def validate_time_format(cls, value: str) -> str:
        if not TIME_PATTERN.match(value):
            raise ValueError("Time must use 24-hour HH:MM format (e.g., '09:15').")
        return value


class SessionCreate(SessionBase):
    """Request payload for creating a new event session."""


class SessionOut(SessionBase):
    """Public response representation of an event session."""

    id: str
    registered_count: int = 0


class RegistrationCreate(BaseModel):
    """Request payload for registering a participant to a session."""

    participant_name: str = Field(..., min_length=2, max_length=100)
    participant_handle: str = Field(..., min_length=2, max_length=50)

    @field_validator("participant_name", "participant_handle")
    @classmethod
    def clean_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field cannot be blank.")
        return cleaned


class RegistrationOut(BaseModel):
    """Public representation of a session registration record."""

    session_id: str
    participant_name: str
    participant_handle: str
