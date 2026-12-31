from dataclasses import dataclass
from enum import StrEnum

from . import Operation


class Status(StrEnum):
    DONE = "done"
    DENIED = "denied"
    CANCELLED = "cancelled"
    LIMIT = "limit"
    MISMATCH = "unverified"
    ERROR = "driver error"


@dataclass(frozen=True)
class Report:
    status: Status
    verified: tuple[Operation, ...]
