import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
