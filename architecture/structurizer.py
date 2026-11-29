from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List
import json


@dataclass
class Person:
    name: str
    description: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "description": self.description}


@dataclass
class Component:
    name: str
    description: str = ""
    technology: str = ""
    responsibilities: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "technology": self.technology,
            "responsibilities": self.responsibilities,
        }


@dataclass
class Container:
    name: str
    technology: str
    description: str = ""
    components: List[Component] = field(default_factory=list)
    links: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "technology": self.technology,
            "description": self.description,
            "components": [component.to_dict() for component in self.components],
            "links": self.links,
        }


@dataclass
class SoftwareSystem:
    name: str
    description: str = ""
    containers: List[Container] = field(default_factory=list)
    people: List[Person] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "people": [person.to_dict() for person in self.people],
            "containers": [container.to_dict() for container in self.containers],
        }


@dataclass
class Workspace:
    name: str
    description: str
    software_systems: List[SoftwareSystem] = field(default_factory=list)
    people: List[Person] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "people": [person.to_dict() for person in self.people],
            "software_systems": [system.to_dict() for system in self.software_systems],
        }

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    def render_c4_system_context(self) -> str:
        lines = [
            "flowchart LR",
            '  User["User"]',
            '  Platform["AgenticAI Platform"]',
            '  LLM["LLM Providers"]',
            '  Data["External Data Services"]',
            '  Storage["Vector Stores / Session State"]',
            "  User --> Platform",
            "  Platform --> LLM",
            "  Platform --> Data",
            "  Platform --> Storage",
        ]
        for system in self.software_systems:
            for container in system.containers:
                lines.append(f'  Platform --> {container.name.title()}["{container.name.title()}"]')
        return "\n".join(lines)

    def render_c4_container(self) -> str:
        lines = ["flowchart LR", '  User["User"]', '  Platform["AgenticAI Platform"]']
        for system in self.software_systems:
            for container in system.containers:
                cid = f"C{abs(hash(container.name))}"
                lines.append(f'  {cid}["{container.name.title()}\\n{container.technology}"]')
                lines.append(f'  Platform --> {cid}')
                for component in container.components:
                    comp_id = f"P{abs(hash(container.name + component.name))}"
                    lines.append(f'  {comp_id}["{component.name}\n{component.technology}"]')
                    lines.append(f'  {cid} --> {comp_id}')
        lines.append('  External["External Tools & APIs"]')
        for system in self.software_systems:
            for container in system.containers:
                cid = f"C{abs(hash(container.name))}"
                lines.append(f'  External --> {cid}')
        return "\n".join(lines)

    def render_c4_component(self) -> str:
        lines = ["flowchart TB"]
        for system in self.software_systems:
            for container in system.containers:
                container_id = f"C{abs(hash(container.name))}"
                lines.append(f'  {container_id}["{container.name.title()}\n{container.technology}"]')
                for component in container.components:
                    comp_id = f"P{abs(hash(container.name + component.name))}"
                    lines.append(f'  {comp_id}["{component.name}\n{component.description}"]')
                    lines.append(f'  {container_id} --> {comp_id}')
        return "\n".join(lines)

    def validate(self) -> None:
        if not self.software_systems:
            raise ValueError("Workspace must contain at least one software system")
        for system in self.software_systems:
            if not system.containers:
                raise ValueError(f"System '{system.name}' must expose at least one container")


Architecture = Workspace


def build_agenticai_workspace() -> Workspace:
    component_map = {
        "perception": Component(
            name="Perception",
            description="Input normalization and intent extraction",
            technology="LLM prompt layer",
            responsibilities=["Accept user input", "Normalize context", "Extract intent"],
        ),
        "cognition": Component(
            name="Cognition",
            description="Reasoning, planning, and tool selection",
            technology="LLM orchestration",
            responsibilities=["Plan workflow", "Select tools", "Apply guardrails"],
        ),
        "action": Component(
            name="Action",
            description="Tool execution and external service integration",
            technology="APIs / MCP / retrieval",
            responsibilities=["Call tools", "Execute actions", "Run retrieval"],
        ),
        "memory": Component(
            name="Memory",
            description="Session state and knowledge persistence",
            technology="Vector stores / state management",
            responsibilities=["Persist context", "Store memory", "Reuse prior state"],
        ),
    }

    containers = [
        Container(
            name="Odyssey",
            technology="OpenAI Agents SDK",
            description="Travel planning assistant",
            components=[
                component_map["perception"],
                component_map["cognition"],
                component_map["action"],
                component_map["memory"],
            ],
            links=["Weather API", "Flights API", "Hotels API"],
        ),
        Container(
            name="Remedy",
            technology="LangChain + Retrieval",
            description="Healthcare assistant with grounded retrieval",
            components=[
                component_map["perception"],
                component_map["cognition"],
                component_map["action"],
                component_map["memory"],
            ],
            links=["ChromaDB", "Medical knowledge base"],
        ),
        Container(
            name="Nexus",
            technology="OpenAI Agents SDK",
            description="Research orchestration assistant",
            components=[
                component_map["perception"],
                component_map["cognition"],
                component_map["action"],
                component_map["memory"],
            ],
            links=["Market data feed", "News sources"],
        ),
        Container(
            name="Athena",
            technology="LangGraph",
            description="Deep research and synthesis workflow",
            components=[
                component_map["perception"],
                component_map["cognition"],
                component_map["action"],
                component_map["memory"],
            ],
            links=["Research pipeline", "Report generation"],
        ),
        Container(
            name="Fifa",
            technology="LangGraph + MCP",
            description="Sports data and world-cup dashboard",
            components=[
                component_map["perception"],
                component_map["cognition"],
                component_map["action"],
                component_map["memory"],
            ],
            links=["Match data API", "Live score tools"],
        ),
    ]

    return Workspace(
        name="AgenticAI Architecture",
        description="A layered, multi-agent architecture for generative AI applications.",
        software_systems=[
            SoftwareSystem(
                name="AgenticAI Platform",
                description="Generative AI platform with app-specific agent containers and shared infrastructure.",
                people=[Person("User", "Primary operator of the system")],
                containers=containers,
            )
        ],
        people=[Person("User", "Primary operator of the system")],
    )


__all__ = [
    "Person",
    "Component",
    "Container",
    "SoftwareSystem",
    "Workspace",
    "Architecture",
    "build_agenticai_workspace",
]
