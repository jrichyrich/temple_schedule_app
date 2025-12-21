from __future__ import annotations

from pathlib import Path
import re
from typing import Dict, Iterable, List, Set, Tuple
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET


def parse_burp_api_paths(path: Path) -> List[Tuple[str, str]]:
    root = ET.fromstring(path.read_text(encoding="utf-8", errors="replace"))
    endpoints: List[Tuple[str, str]] = []
    for item in root.findall("item"):
        method = (item.findtext("method") or "").strip().upper()
        path_text = (item.findtext("path") or "").strip()
        if not path_text.startswith("/api/"):
            continue
        base_path = urlsplit(path_text).path
        endpoints.append((method, base_path))
    return endpoints


def parse_openapi_paths(path: Path) -> Dict[str, Set[str]]:
    paths: Dict[str, Set[str]] = {}
    current_path: str | None = None
    in_paths = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("paths:"):
            in_paths = True
            continue
        if not in_paths:
            continue
        if line.startswith("  /") and line.endswith(":"):
            current_path = line.strip()[:-1]
            paths[current_path] = set()
            continue
        if current_path:
            match = re.match(r"^\s{4}(get|post|delete|put|patch|head|options):", line)
            if match:
                paths[current_path].add(match.group(1).upper())
    return paths


def template_to_regex(path_template: str) -> re.Pattern:
    pattern = re.sub(r"\{[^/]+\}", r"[^/]+", path_template)
    return re.compile(rf"^{pattern}$")


def find_unmatched(
    endpoints: Iterable[Tuple[str, str]], openapi_paths: Dict[str, Set[str]]
) -> List[Tuple[str, str]]:
    unmatched: List[Tuple[str, str]] = []
    templates = [(method, template_to_regex(path)) for path, methods in openapi_paths.items() for method in methods]
    for method, path in endpoints:
        if not any(m == method and regex.match(path) for m, regex in templates):
            unmatched.append((method, path))
    return unmatched
