"""Session 2 (STARTER) — Pydantic data models for the Developer Event Platform API."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

SessionCategory = Literal["python", "backend", "ai", "challenge", "panel"]


class SessionOut(BaseModel):
    """Public representation of an event session."""

    id: str
    title: str
    category: SessionCategory
    start_time: str
    end_time: str
    duration_minutes: int
    description: str
    registered_count: int = 0
    capacity: int = 60


class SessionCreate(BaseModel):
    """Request payload for creating a new session.

    TODO: Add validation constraints using `Field(...)`:
    - title: min_length=3, max_length=120
    - duration_minutes: ge=15, le=240
    - capacity: ge=1, le=500 (default 60)
    """

    title: str
    category: SessionCategory
    start_time: str
    end_time: str
    duration_minutes: int
    description: str
    capacity: int = 60


class RegistrationCreate(BaseModel):
    """Request payload for registering a participant to a session."""

    participant_name: str = Field(..., min_length=2, max_length=100)
    participant_handle: str = Field(..., min_length=2, max_length=50)
