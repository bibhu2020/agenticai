"""Compatibility imports for the Structurizer-based architecture model."""

from .structurizer import Architecture, Component, Container, Person, SoftwareSystem, Workspace

# Backward-compatible aliases for the earlier codebase surface.
Application = Container
AgentSpec = Component
Layer = Component
Tool = dict

__all__ = [
    "Architecture",
    "Application",
    "AgentSpec",
    "Component",
    "Container",
    "Layer",
    "Person",
    "SoftwareSystem",
    "Tool",
    "Workspace",
]
