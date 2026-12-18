#!/usr/bin/env python3
"""Python runner and input validator for dat-chart-selection-truthful-viz."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "218",
  "slug": "dat-chart-selection-truthful-viz",
  "title": "Selecting Honest Chart Types and Avoiding Misleading Axes",
  "description": "Recommends the most effective chart type for a given analytical comparison and audits existing charts for truncated axes, dual-axis distortion, aspect-ratio manipulation, and poor encoding.",
  "category": "Data Analytics & Spreadsheets",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Data Relationship",
      "detail": "What is being shown (trend over time, category ranking, distribution, part-to-whole, correlation)."
    },
    {
      "field": "Series & Cardinality",
      "detail": "Number of categories, series, and data points."
    },
    {
      "field": "Existing Chart (Optional)",
      "detail": "Description or image/spec of an existing chart to audit."
    },
    {
      "field": "Target Medium",
      "detail": "Executive slide, interactive BI dashboard, or written report."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Match Analytical Intent to Chart Type",
      "actions": [
        "Map intent: Time trend -> Line; Category ranking -> Sorted horizontal bar; Distribution -> Histogram/Boxplot/Beeswarm; Correlation -> Scatter; Part-to-whole (<=4 parts) -> Stacked bar.",
        "Replace 3D charts, radar charts, and >5-slice pie charts with high-precision linear encodings."
      ]
    },
    {
      "stepTitle": "Audit Axes, Scales, and Baselines",
      "actions": [
        "Verify all bar/area charts start at 0; if a line chart uses a non-zero baseline, add an explicit axis break or clear label.",
        "Eliminate dual y-axes where crossing lines create fake visual intersections; split into aligned vertical panels."
      ]
    },
    {
      "stepTitle": "Optimize Color, Labeling, and Hierarchy",
      "actions": [
        "Highlight only the focal series in accent color and mute comparison/baseline series in gray.",
        "Replace diagonal x-axis text by switching to horizontal bars or using clean date tick intervals."
      ]
    },
    {
      "stepTitle": "Write Action-Oriented Titles and Annotations",
      "actions": [
        "Craft a title stating the key insight and a subtitle specifying metric, unit, and date range.",
        "Annotate key inflection points (launches, outages, policy changes) directly on the chart."
      ]
    },
    {
      "stepTitle": "Verify Accessibility and Lie-Factor Integrity",
      "actions": [
        "Check color contrast and colorblind-safe palette compatibility (e.g., Viridis, Okabe-Ito, or blue/orange instead of red/green alone).",
        "Confirm visual area/length proportions match underlying numeric ratios (Lie Factor near 1.0)."
      ]
    }
  ],
  "rules": [
    "Lie Factor = (Size of effect shown in graphic) / (Size of effect in data); target Lie Factor = 1.0.",
    "Bar Chart Rule: bar_baseline MUST equal 0.",
    "Max Pie Slices <= 4 (otherwise use a sorted horizontal bar chart)."
  ],
  "pitfalls": [
    "Truncating a bar chart y-axis at 90% to make a 2% difference look like a 300% jump.",
    "Using rainbow palettes for sequential numeric data instead of a perceptually uniform single-hue gradient.",
    "Plotting cumulative totals to make flat or declining weekly activity look like continuous growth."
  ],
  "checklist": [
    "Recommended chart type and layout specification with rationale.",
    "Axis, scale, and Lie-Factor audit results (passing or specific fixes).",
    "Insight-driven title, subtitle, and annotation copy.",
    "Color and accessibility check (legible labels, colorblind-safe palette)."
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
