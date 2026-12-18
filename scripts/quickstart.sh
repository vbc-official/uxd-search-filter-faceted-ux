#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="291"
SKILL_SLUG="uxd-search-filter-faceted-ux"
REPO_URL="https://github.com/vbc-official/uxd-search-filter-faceted-ux.git"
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
  printf '  - %s: %s\n' "Dataset & Facet Schema" "Searchable fields, filter types (multi-select, range, date, boolean), and typical result volume."
  printf '  - %s: %s\n' "Sort & Ranking Options" "Default sort (Relevance, Newest, Price) and user-selectable sort modes."
  printf '  - %s: %s\n' "Latency Profile" "Whether filtering is instant client-side or async server-side requiring debounce/apply."
  printf '  - %s: %s\n' "Responsive Targets" "Desktop sidebar/top-bar layout and mobile filter sheet behavior."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Search & faceted filter layout spec for desktop and mobile drawer."
  printf '%s\n' "2. [ ] Applied filter chip bar, result counter, and sort control specification."
  printf '%s\n' "3. [ ] Zero-result recovery state with one-click filter relaxation and typo fallback."
  printf '%s\n' "4. [ ] URL state synchronization and keyboard accessibility checklist."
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
