"""Shared contracts for the DeepOrbit editor workflow."""

from dataclasses import dataclass
from enum import StrEnum


class Mode(StrEnum):
    ASK = "ask"
    GUIDE = "guide"
    ACT = "act"


class Operation(StrEnum):
    OPEN = "open"
    WRITE = "write"


@dataclass(frozen=True)
class Snapshot:
    target: str
    revision: int
    opened: bool
    text: str


@dataclass(frozen=True)
class Action:
    operation: Operation
    before: Snapshot
    text: str = ""
