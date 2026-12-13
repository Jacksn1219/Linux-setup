from dataclasses import dataclass
from pathlib import Path

@dataclass(slots=True)
class Module:
    name: str
    description: str
    version: str
    required: bool
    deprecated: bool
    depends: list[str]
    path: Path
