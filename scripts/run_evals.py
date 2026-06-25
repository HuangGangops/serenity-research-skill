#!/usr/bin/env python3
"""Deterministic checks for Serenity Research Skill evaluation cases.

This script validates eval case structure and, when a response directory is
provided, checks generated responses for required and forbidden terms.

Usage:
  python scripts/run_evals.py
  python scripts/run_evals.py --response-dir evals/responses
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List


def load_cases(path: Path) -> List[Dict[str, Any]]:
    cases: List[Dict[str, Any]] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            case = json.loads(line)
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{line_no}: invalid JSON: {exc}") from exc
        cases.append(case)
    return cases


def require_list(case: Dict[str, Any], key: str) -> List[str]:
    value = case.get(key, [])
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise SystemExit(f"Case {case.get('id', '<missing>')} field {key} must be a list of strings")
    return value


def validate_case_schema(case: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    for key in ("id", "prompt", "mode"):
        if not isinstance(case.get(key), str) or not case[key].strip():
            errors.append(f"missing string field: {key}")
    for key in ("required_files", "required_response_terms", "forbidden_response_terms"):
        require_list(case, key)
    return errors


def find_missing_terms(text: str, terms: Iterable[str]) -> List[str]:
    return [term for term in terms if term not in text]


def find_present_terms(text: str, terms: Iterable[str]) -> List[str]:
    return [term for term in terms if term in text]


def main() -> None:
    parser = argparse.ArgumentParser(description="Run deterministic Serenity Research Skill eval checks")
    parser.add_argument("--root", default=".", help="Skill root directory")
    parser.add_argument("--cases", default="evals/cases.jsonl", help="JSONL eval case file")
    parser.add_argument("--response-dir", help="Optional directory with <case-id>.md responses")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    cases_path = (root / args.cases).resolve()
    if not cases_path.exists():
        raise SystemExit(f"Missing cases file: {cases_path}")

    cases = load_cases(cases_path)
    failures: List[str] = []
    checked_responses = 0

    for case in cases:
        for error in validate_case_schema(case):
            failures.append(f"{case.get('id', '<missing>')}: {error}")
            continue

        for rel_path in require_list(case, "required_files"):
            if not (root / rel_path).exists():
                failures.append(f"{case['id']}: missing required file {rel_path}")

        if args.response_dir:
            response_path = root / args.response_dir / f"{case['id']}.md"
            if not response_path.exists():
                failures.append(f"{case['id']}: missing response file {response_path}")
                continue
            checked_responses += 1
            response = response_path.read_text(encoding="utf-8")
            missing = find_missing_terms(response, require_list(case, "required_response_terms"))
            forbidden = find_present_terms(response, require_list(case, "forbidden_response_terms"))
            if missing:
                failures.append(f"{case['id']}: response missing required terms: {', '.join(missing)}")
            if forbidden:
                failures.append(f"{case['id']}: response contains forbidden terms: {', '.join(forbidden)}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        raise SystemExit(1)

    if args.response_dir:
        print(f"OK: {len(cases)} cases validated, {checked_responses} responses checked")
    else:
        print(f"OK: {len(cases)} cases validated; response checks skipped")


if __name__ == "__main__":
    main()


