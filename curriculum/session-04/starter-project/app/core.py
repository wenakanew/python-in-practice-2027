"""Core application logic for the Build Challenge starter project.

Keep business logic separated from CLI/API input and output so your team
can write fast, reliable pytest checks.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ResourceItem:
    """Example domain record for a Python learning resource finder."""

    title: str
    topic: str
    level: str
    url: str


SAMPLE_RESOURCES: tuple[ResourceItem, ...] = (
    ResourceItem(
        title="The Python Tutorial",
        topic="python",
        level="beginner",
        url="https://docs.python.org/3/tutorial/",
    ),
    ResourceItem(
        title="FastAPI Official Tutorial",
        topic="backend",
        level="intermediate",
        url="https://fastapi.tiangolo.com/tutorial/",
    ),
    ResourceItem(
        title="pytest Getting Started",
        topic="testing",
        level="beginner",
        url="https://docs.pytest.org/en/stable/getting-started.html",
    ),
    ResourceItem(
        title="scikit-learn User Guide",
        topic="ai",
        level="intermediate",
        url="https://scikit-learn.org/stable/user_guide.html",
    ),
)


def filter_resources(
    items: tuple[ResourceItem, ...] = SAMPLE_RESOURCES,
    topic: str | None = None,
    level: str | None = None,
) -> list[ResourceItem]:
    """Filter resources by optional topic and difficulty level."""
    norm_topic = topic.strip().lower() if topic else None
    norm_level = level.strip().lower() if level else None

    results: list[ResourceItem] = []
    for item in items:
        if norm_topic and item.topic.lower() != norm_topic:
            continue
        if norm_level and item.level.lower() != norm_level:
            continue
        results.append(item)
    return results
