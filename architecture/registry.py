from __future__ import annotations

from .structurizer import build_agenticai_workspace

APPLICATIONS_BY_NAME = {
    "odyssey": "Odyssey",
    "remedy": "Remedy",
    "nexus": "Nexus",
    "athena": "Athena",
    "fifa": "Fifa",
}


def build_agenticai_architecture():
    return build_agenticai_workspace()
