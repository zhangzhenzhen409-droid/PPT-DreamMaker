from __future__ import annotations

from .base import ThemeBase

_REGISTRY: dict[str, type[ThemeBase]] = {}


def register_theme(cls: type[ThemeBase]) -> type[ThemeBase]:
    instance = cls()
    _REGISTRY[instance.name] = cls
    return cls


def get_theme(name: str) -> ThemeBase:
    if name not in _REGISTRY:
        available = ", ".join(_REGISTRY.keys()) or "(none)"
        raise ValueError(f"Unknown theme: '{name}'. Available: {available}")
    return _REGISTRY[name]()


def list_themes() -> list[dict[str, str]]:
    return [
        {"name": cls().name, "display_name": cls().display_name, "description": cls().description}
        for cls in _REGISTRY.values()
    ]
