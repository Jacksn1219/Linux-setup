#!/usr/bin/env python3
from __future__ import annotations
from core.models import Module

def resolve_dependencies(modules: list[Module]) -> list[Module]:
    """Resolve module dependencies using a topological sort."""
    module_lookup = {module.name: module for module in modules}

    resolved: list[Module] = []
    visited: set[str] = set()
    visiting: set[str] = set()

    def visit(module: Module) -> None:
        if module.name in visited:
            return
        if module.name in visiting:
            raise RuntimeError(
                f"Circular dependency detected involving '{module.name}'."
            )

        visiting.add(module.name)
        for dependency in module.depends:

            if dependency not in module_lookup:
                raise RuntimeError(
                    f"Module '{module.name}' depends on unknown module '{dependency}'."
                )
            visit(module_lookup[dependency])
        visiting.remove(module.name)
        visited.add(module.name)
        resolved.append(module)

    for module in modules:
        visit(module)

    return resolved
