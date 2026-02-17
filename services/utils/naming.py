from __future__ import annotations

import re

_INVALID_CHARS = r"[\\/:*?\"<>|]"


def sanitize_filename(name: str) -> str:
    cleaned = re.sub(_INVALID_CHARS, "", name)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned
