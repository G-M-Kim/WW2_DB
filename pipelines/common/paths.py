"""Canonical workspace directory definitions and auto-creation helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List

REPO_ROOT = Path(__file__).resolve().parents[2]

COUNTRY_CODE_TO_SLUG: Dict[str, str] = {
    "DE": "germany",
    "FR": "france",
    "GB": "united-kingdom",
    "US": "united-states",
    "JP": "japan",
    "IT": "italy",
    "SU": "soviet-union",
}

COUNTRY_SLUG_TO_CODE: Dict[str, str] = {v: k for k, v in COUNTRY_CODE_TO_SLUG.items()}

COUNTRY_NAMES_KO: Dict[str, str] = {
    "germany": "독일",
    "france": "프랑스",
    "united-kingdom": "영국",
    "united-states": "미국",
    "japan": "일본",
    "italy": "이탈리아",
    "soviet-union": "소련",
}

TRACK_A_SUBFOLDERS: List[str] = [
    "00_prewar_background",
    "1936",
    "1937",
    "1938",
    "1939",
    "1940",
    "1941",
    "1942",
    "1943",
    "1944",
    "1945",
    "99_postwar_settlement",
]

TRACK_B_COUNTRIES: List[str] = [
    "germany",
    "france",
    "united-kingdom",
    "united-states",
    "japan",
    "italy",
    "soviet-union",
]


def required_directories(root: Path = REPO_ROOT) -> List[Path]:
    """Return the complete list of canonical directories for WW2_Archive."""
    dirs: List[Path] = [
        root / "docs",
        root / "docs" / "templates",
        root / "state",
        root / "issues" / "pending" / "track_a",
        root / "issues" / "pending" / "track_b",
        root / "issues" / "resolved" / "track_a",
        root / "issues" / "resolved" / "track_b",
        root / "issues" / "ai_supplement_packs",
        root / "content" / "supplements" / "track_a",
        root / "content" / "supplements" / "track_b",
        root / "data" / "track_a" / "full_json",
        root / "data" / "track_a" / "ai_digest",
        root / "data" / "track_b" / "full_json",
        root / "curated" / "track_a" / "timeline_v2",
        root / "curated" / "track_b",
        root / "media" / "assets",
        root / "reports",
        root / "pipelines" / "common",
        root / "pipelines" / "track_b",
        root / "pipelines" / "track_a",
        root / "dist_data",
        root / "web" / "wiki",
        root / "web" / "timeline",
        root / ".github" / "workflows",
    ]
    for sub in TRACK_A_SUBFOLDERS:
        dirs.append(root / "content" / "track_a_timeline" / sub)
    for country in TRACK_B_COUNTRIES:
        dirs.append(root / "content" / "track_b_countries" / country)
        dirs.append(root / "data" / "track_b" / "full_json" / country)
    return dirs


def ensure_workspace_dirs(root: Path = REPO_ROOT, create_gitkeep: bool = False) -> List[Path]:
    """Create all canonical workspace directories if they do not already exist."""
    created = required_directories(root)
    for d in created:
        d.mkdir(parents=True, exist_ok=True)
        if create_gitkeep and not any(d.iterdir()):
            (d / ".gitkeep").write_text("", encoding="utf-8")
    return created
