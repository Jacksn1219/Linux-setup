from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Package:
    manager: str
    name: str


@dataclass(slots=True)
class Module:
    name: str
    description: str
    version: str

    required: bool
    deprecated: bool

    depends: list[str]

    path: Path

    package_script: Path
    install_script: Path

    packages: list[Package]
