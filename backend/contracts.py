"""Shared transport contracts for ingestion, graph writes and response streaming."""

from datetime import UTC, datetime
from typing import Annotated, Literal, Self

from pydantic import (
    AfterValidator,
    AwareDatetime,
    BaseModel,
    BeforeValidator,
    ConfigDict,
    Field,
    StringConstraints,
    model_validator,
)

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


def _timestamp(value: object) -> object:
    if isinstance(value, datetime) or (isinstance(value, str) and "T" in value):
        return value
    raise ValueError("expected an ISO timestamp with time and offset")


Instant = Annotated[
    AwareDatetime,
    BeforeValidator(_timestamp),
    AfterValidator(lambda stamp: stamp.astimezone(UTC)),
]
Status = Literal["observed", "inferred"]


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class Citation(Contract):
    source: Literal["slack", "github", "jira"]
    id: Text


class Evidence(Citation):
    time: Instant
    actor: Text
    text: Text

    @property
    def citation(self) -> Citation:
        return Citation(source=self.source, id=self.id)


class Event(Contract):
    evidence: Evidence
    ingested_at: Instant


class Entity(Contract):
    id: Text
    kind: Literal[
        "person", "technology", "service", "incident", "commit", "ticket", "deployment"
    ]
    name: Text
    first_seen: Instant
    last_seen: Instant

    @model_validator(mode="after")
    def check_interval(self) -> Self:
        if self.last_seen < self.first_seen:
            raise ValueError("last_seen precedes first_seen")
        return self


class Relationship(Contract):
    subject: Text
    predicate: Literal[
        "ADVOCATED_FOR",
        "ARGUED_AGAINST",
        "COMMITTED_CODE",
        "MENTIONED",
        "DEPLOYED",
        "LINKED_TO",
    ]
    object: Text
    occurred_at: Instant
    citation: Citation
    status: Status


class Segment(Contract):
    text: Text
    status: Status
    citations: tuple[Citation, ...] = Field(min_length=1)


class Investigation(Contract):
    events: tuple[Event, ...]
    entities: tuple[Entity, ...] = ()
    relationships: tuple[Relationship, ...] = ()
    segments: tuple[Segment, ...] = ()

    @model_validator(mode="after")
    def check_references(self) -> Self:
        times = {e.evidence.citation: e.evidence.time for e in self.events}
        nodes = {node.id: node for node in self.entities}
        if len(times) != len(self.events) or len(nodes) != len(self.entities):
            raise ValueError("duplicate evidence key or entity ID")
        for edge in self.relationships:
            if times.get(edge.citation) != edge.occurred_at:
                raise ValueError("edge must match retrieved evidence and time")
            for key in (edge.subject, edge.object):
                node = nodes.get(key)
                if (
                    not node
                    or not node.first_seen <= edge.occurred_at <= node.last_seen
                ):
                    raise ValueError("unknown endpoint or edge outside entity interval")
        for segment in self.segments:
            if any(ref not in times for ref in segment.citations):
                raise ValueError("citation outside retrieved evidence")
        return self

    def timeline(self) -> list[Evidence]:
        return sorted(
            (event.evidence for event in self.events),
            key=lambda row: (row.time, row.source, row.id),
        )
