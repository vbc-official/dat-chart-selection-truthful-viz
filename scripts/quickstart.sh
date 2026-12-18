#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="218"
SKILL_SLUG="dat-chart-selection-truthful-viz"
REPO_URL="https://github.com/vbc-official/dat-chart-selection-truthful-viz.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Data Relationship" "What is being shown (trend over time, category ranking, distribution, part-to-whole, correlation)."
  printf '  - %s: %s\n' "Series & Cardinality" "Number of categories, series, and data points."
  printf '  - %s: %s\n' "Existing Chart (Optional)" "Description or image/spec of an existing chart to audit."
  printf '  - %s: %s\n' "Target Medium" "Executive slide, interactive BI dashboard, or written report."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Recommended chart type and layout specification with rationale."
  printf '%s\n' "2. [ ] Axis, scale, and Lie-Factor audit results (passing or specific fixes)."
  printf '%s\n' "3. [ ] Insight-driven title, subtitle, and annotation copy."
  printf '%s\n' "4. [ ] Color and accessibility check (legible labels, colorblind-safe palette)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
