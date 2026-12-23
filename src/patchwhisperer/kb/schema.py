from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Tier = Literal["S", "A", "B", "C", "D", "?"]
Trend = Literal["rising", "stable", "falling", "?"]


class Build(BaseModel):
    name: str
    damage: Literal["gun", "spirit", "hybrid"]
    core_items: list[str] = []
    popularity: Literal["primary", "secondary", "niche"]
    notes: str = ""


class Matchups(BaseModel):
    beats: list[str] = []
    loses_to: list[str] = []


class HeroState(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    name: str
    role: str = ""
    archetypes: list[str] = []
    tier: Tier = "?"
    trend: Trend = "?"
    why: str = ""
    core_items: list[str] = []
    build_variants: list[str] = []
    enabled_by: list[str] = []
    countered_by: list[str] = []
    last_changed_patch: str | None = None
    notes: str = ""
    builds: list[Build] = []
    matchups: Matchups = Field(default_factory=Matchups)
    matchup_notes: str = ""
    confidence: float | None = None
    released_on: str | None = None  # YYYY-MM-DD, set for roster-added heroes
    provisional: bool = False


class EventItem(BaseModel):
    name: str
    class_name: str
    tier: int
    slot: Literal["weapon", "vitality", "spirit"]
    active: bool
    effect: str
    short: str = ""  # the effect in one line, for the picks
    limit: str = ""


class PatchEvent(BaseModel):
    """A time-limited event, kept beside its patch and out of items.yaml so its
    items never pass for permanent shop items."""

    name: str
    when: str
    rules: list[str]
    opens: dict[int, str]
    note: str = ""
    items: list[EventItem]


class ItemState(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    name: str
    role: str = ""
    bought_by: list[str] = []
    slot: str | None = None
    tier: int | None = None
    notes: str = ""
