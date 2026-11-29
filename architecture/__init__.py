"""Structurizr-style architecture modeling for the AgenticAI monorepo."""

from .structurizer import (
    Architecture,
    Component,
    Container,
    Person,
    SoftwareSystem,
    Workspace,
    build_agenticai_workspace,
)
from .registry import APPLICATIONS_BY_NAME, build_agenticai_architecture

__all__ = [
    "Architecture",
    "Component",
    "Container",
    "Person",
    "SoftwareSystem",
    "Workspace",
    "APPLICATIONS_BY_NAME",
    "build_agenticai_workspace",
    "build_agenticai_architecture",
]
