from __future__ import annotations

import argparse
import json

from .registry import build_agenticai_architecture


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the AgenticAI architecture via the Structurizr-inspired model.")
    parser.add_argument("--json", action="store_true", help="Print the model as JSON")
    parser.add_argument("--summary", action="store_true", help="Print a short summary")
    parser.add_argument("--c4-context", action="store_true", help="Print the C4 system context diagram")
    parser.add_argument("--c4-container", action="store_true", help="Print the C4 container diagram")
    parser.add_argument("--c4-component", action="store_true", help="Print the C4 component diagram")
    args = parser.parse_args()

    architecture = build_agenticai_architecture()
    architecture.validate()

    if args.summary:
        print(f"Architecture: {architecture.name}")
        print(f"Description: {architecture.description}")
        print(f"Software systems: {len(architecture.software_systems)}")
        print(f"Containers: {sum(len(system.containers) for system in architecture.software_systems)}")
        return

    if args.c4_context:
        print(architecture.render_c4_system_context())
        return

    if args.c4_container:
        print(architecture.render_c4_container())
        return

    if args.c4_component:
        print(architecture.render_c4_component())
        return

    if args.json:
        print(architecture.to_json())
        return

    print(json.dumps({
        "name": architecture.name,
        "description": architecture.description,
        "software_systems": [system.name for system in architecture.software_systems],
        "containers": [container.name for system in architecture.software_systems for container in system.containers],
    }, indent=2))


if __name__ == "__main__":
    main()
