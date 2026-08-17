#!/usr/bin/env python3
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "SOURCE_PROVENANCE.md",
    "LICENSE",
    "CITATION.cff",
    "results/summary.csv",
    "results/raw/mvtec.log",
    "results/raw/visa.log",
    "results/diagnostic_raw/mvtec_multilayer.log",
    "results/diagnostic_raw/visa_multilayer.log",
]

FORBIDDEN_SUFFIXES = {
    ".pt",
    ".pth",
    ".ckpt",
    ".onnx",
    ".pkl",
    ".pickle",
    ".tar",
    ".tar.gz",
    ".zip",
}

LEAK_PATTERNS = [
    re.compile(r"/home/"),
    re.compile(r"\\Users\\", re.IGNORECASE),
    re.compile(r"hammad-25", re.IGNORECASE),
    re.compile(r"gpuadmin", re.IGNORECASE),
    re.compile(r"Discrimination-Guarded", re.IGNORECASE),
]

EXPECTED = {
    ("mvtec", "final-layer"): (91.1, 81.4, 91.6, 96.4),
    ("visa", "final-layer"): (95.5, 86.7, 82.0, 85.3),
    ("mvtec", "multi-layer diagnostic"): (88.2, 80.5, 91.6, 96.4),
    ("visa", "multi-layer diagnostic"): (93.9, 83.6, 82.0, 85.3),
}


def fail(message: str) -> None:
    print(message)
    raise SystemExit(1)


def is_forbidden(path: Path) -> bool:
    text = str(path)
    return any(text.endswith(suffix) for suffix in FORBIDDEN_SUFFIXES)


def scan_text(path: Path) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return
    for pattern in LEAK_PATTERNS:
        if pattern.search(text):
            fail(f"Machine/path leakage: {path.relative_to(ROOT)}")


def verify_summary() -> None:
    summary = ROOT / "results" / "summary.csv"
    rows = list(csv.DictReader(summary.read_text(encoding="utf-8").splitlines()))
    seen = set()
    for row in rows:
        key = (row["dataset"], row["protocol"])
        seen.add(key)
        if key not in EXPECTED:
            fail(f"Unexpected summary row: {key}")
        got = (
            float(row["pixel_auroc"]),
            float(row["pixel_aupro"]),
            float(row["image_auroc"]),
            float(row["image_ap"]),
        )
        expected = EXPECTED[key]
        if any(abs(a - b) > 1e-6 for a, b in zip(got, expected)):
            fail(f"Unexpected metric values for {key}: {got} != {expected}")
        source_log = ROOT / row["source_log"]
        if not source_log.exists():
            fail(f"Missing source log referenced by summary: {row['source_log']}")
    missing = set(EXPECTED) - seen
    if missing:
        fail(f"Missing summary rows: {sorted(missing)}")


def main() -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            fail(f"Missing required file: {rel}")

    for path in ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.is_file() and is_forbidden(path):
            fail(f"Forbidden binary/archive file present: {path.relative_to(ROOT)}")
        if path.name == "verify_repository.py":
            continue
        if path.is_file() and path.suffix.lower() in {".md", ".txt", ".csv", ".json", ".py", ".cff", ".log", ".yml", ""}:
            scan_text(path)

    verify_summary()
    print("Repository verification: PASSED")
    print("Datasets: mvtec, visa")
    print("Protocols: final-layer, multi-layer diagnostic")


if __name__ == "__main__":
    main()
