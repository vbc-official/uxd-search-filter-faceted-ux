#!/usr/bin/env python3
"""Python runner and input validator for uxd-search-filter-faceted-ux."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "291",
  "slug": "uxd-search-filter-faceted-ux",
  "title": "Fast Faceted Search, Applied Filter Chips, and Zero-Result Recovery",
  "description": "Designs responsive search and faceted filtering experiences with instant feedback, removable filter chips, result counts, and zero-result recovery paths.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Dataset & Facet Schema",
      "detail": "Searchable fields, filter types (multi-select, range, date, boolean), and typical result volume."
    },
    {
      "field": "Sort & Ranking Options",
      "detail": "Default sort (Relevance, Newest, Price) and user-selectable sort modes."
    },
    {
      "field": "Latency Profile",
      "detail": "Whether filtering is instant client-side or async server-side requiring debounce/apply."
    },
    {
      "field": "Responsive Targets",
      "detail": "Desktop sidebar/top-bar layout and mobile filter sheet behavior."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Structure Search Bar, Autocomplete, and Scope",
      "actions": [
        "Place a prominent search input with clear example hint text (e.g., 'Search by name, SKU, or tag') and an instant clear ('X') button.",
        "Add debounced (200-300ms) typeahead suggestions or recent searches when helpful."
      ]
    },
    {
      "stepTitle": "Design Facet Controls & Result Count Previews",
      "actions": [
        "Order facets by frequency of use; collapse secondary facets by default and truncate long option lists (> 6-8 items) with 'Show more' or inline facet search.",
        "Display dynamic counts next to each facet option to prevent blind trial-and-error."
      ]
    },
    {
      "stepTitle": "Specify Applied Filter Chips & Sort Controls",
      "actions": [
        "Render one removable chip per active filter (e.g., 'Status: Active x') plus a 'Clear all' link when >= 2 filters are active.",
        "Separate Sort dropdown clearly from Filter controls and display total matching results ('Showing 42 of 310 items')."
      ]
    },
    {
      "stepTitle": "Design Mobile Filter Drawer & Apply Semantics",
      "actions": [
        "On mobile, trigger a bottom sheet or full-height drawer showing active filter count on the trigger button ('Filters (3)').",
        "Provide a sticky footer with 'Reset' and live-counted 'Show 42 results' CTA."
      ]
    },
    {
      "stepTitle": "Build Zero-Result Recovery & Query Resilience",
      "actions": [
        "When 0 results match, show which query and filters produced the empty set, offer one-click filter relaxation, and suggest popular/related items.",
        "Support typo tolerance and highlight matched terms in result snippets."
      ]
    }
  ],
  "rules": [
    "Debounce Window: 200-300ms for live search/typeahead; immediate optimistic chip state with subtle loading bar on list.",
    "Facet Option Cap: Show top 5-7 options per facet before 'Show more' or in-facet search box.",
    "URL State Rule: Every filter, query, sort, and page offset must serialize to URL query params for back-button and link-sharing integrity."
  ],
  "pitfalls": [
    "Resetting the entire page scroll or wiping other active filters when a user toggles one checkbox.",
    "Forcing users to click 'Apply' on desktop checkboxes when instant filtering is expected, or firing 10 redundant API calls while dragging a price slider.",
    "Showing a blank white area on zero results without telling the user which active filter caused the mismatch."
  ],
  "checklist": [
    "Search & faceted filter layout spec for desktop and mobile drawer.",
    "Applied filter chip bar, result counter, and sort control specification.",
    "Zero-result recovery state with one-click filter relaxation and typo fallback.",
    "URL state synchronization and keyboard accessibility checklist."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
