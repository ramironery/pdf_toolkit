from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class OperationResult:
    success: bool
    message: str
    output_files: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


@dataclass(slots=True)
class PageRange:
    start: int
    end: int

    def __post_init__(self) -> None:
        if self.start < 1:
            raise ValueError("start deve ser >= 1")
        if self.end < self.start:
            raise ValueError("end deve ser >= start")
