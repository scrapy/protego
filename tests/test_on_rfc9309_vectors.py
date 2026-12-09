"""Test cases from RFC 9309 test vectors 1.0.0 by Synapse,
https://synapsereality.io/open-source/answer-crawler-check/rfc9309-test-vectors/,
CC BY 4.0, https://creativecommons.org/licenses/by/4.0/

The RFC 9309 section each vector targets is kept in the data file; the
sentences quoted from the RFC itself are not, as that text belongs to the
IETF Trust and isn't covered by the above licence.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from protego import Protego

vectors_path = Path(__file__).parent / "test_data" / "rfc9309" / "test_vectors.json"
vectors: list[dict[str, Any]] = json.loads(vectors_path.read_text(encoding="utf-8"))["vectors"]


@pytest.mark.parametrize("vector", vectors, ids=lambda vector: vector["id"])
def test_rfc9309_vector(vector: dict[str, Any]) -> None:
    rp = Protego.parse(content=vector["robots_txt"])
    allowed = rp.can_fetch(vector["path"], vector["user_agent"])
    assert allowed == (vector["expected"] == "allowed"), vector["reason"]
