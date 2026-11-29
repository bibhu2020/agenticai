# Structurizr-style Architecture Model

This folder now uses a Structurizr-inspired, architecture-as-code model instead of the earlier custom dataclass-only version.

## What it gives you

- A structured `Workspace` model representing the overall system
- `SoftwareSystem`, `Container`, and `Component` hierarchy
- C4-style rendering for system context, container, and component views
- JSON export and a simple CLI for architecture generation

## Quick usage

```bash
cd /home/azure/agenticai
python3 -m architecture.main --summary
python3 -m architecture.main --json
python3 -m architecture.main --c4-context
python3 -m architecture.main --c4-container
python3 -m architecture.main --c4-component
```

## Core concepts

- `Person`: external actor / user
- `Component`: internal responsibility or layer
- `Container`: major application runtime such as Odyssey or Remedy
- `SoftwareSystem`: the monorepo platform boundary
- `Workspace`: the full architecture model

## Example

```python
from architecture.registry import build_agenticai_architecture

architecture = build_agenticai_architecture()
architecture.validate()
print(architecture.to_json())
```

## Why this is better

This is closer to a real architecture-as-code toolchain:
- readable as code
- exportable to diagram formats
- suitable for C4 thinking
- easy to evolve as the repo grows
