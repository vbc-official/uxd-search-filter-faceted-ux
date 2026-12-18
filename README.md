# Fast Faceted Search, Applied Filter Chips, and Zero-Result Recovery (Thiết kế tìm kiếm đa diện nhanh, thẻ lọc đang chọn và phục hồi khi không có kết quả)

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-search-filter-faceted-ux` | **License:** MIT

- **EN:** Designs responsive search and faceted filtering experiences with instant feedback, removable filter chips, result counts, and zero-result recovery paths.
- **VI:** **Thiết kế tìm kiếm đa diện nhanh, thẻ lọc đang chọn và phục hồi khi không có kết quả** - Thiết kế trải nghiệm tìm kiếm và lọc đa chiều (faceted search) với phản hồi tức thì, thẻ bộ lọc dễ gỡ bỏ, đếm số lượng kết quả và lối thoát hữu ích khi kết quả bằng không.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Fast Faceted Search, Applied Filter Chips, and Zero-Result Recovery** (**Thiết kế tìm kiếm đa diện nhanh, thẻ lọc đang chọn và phục hồi khi không có kết quả**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Designing e-commerce catalogs, SaaS directories, log viewers, or knowledge-base search interfaces.
- Fixing slow or confusing filter sidebars where users lose track of active constraints or hit dead-end empty pages.
- Optimizing mobile filter drawers and URL-shareable search states.

**Sample Prompts (EN / VI):**
- *"Use `uxd-search-filter-faceted-ux` to execute Fast Faceted Search, Applied Filter Chips, and Zero-Result Recovery for my current project."*
- *"Áp dụng skill `uxd-search-filter-faceted-ux` (Thiết kế tìm kiếm đa diện nhanh, thẻ lọc đang chọn và phục hồi khi không có kết quả) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Fast Faceted Search, Applied Filter Chips, and Zero-Result Recovery."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Keep active filters visible at all times via removable chips above the result list, paired with a single 'Clear all' action.
- Show result counts next to facet values and disable or gray out zero-count combinations before users click into dead ends.
- Synchronize search queries, active filters, and sort order with URL parameters so views are bookmarkable and shareable.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Dataset & Facet Schema** | Searchable fields, filter types (multi-select, range, date, boolean), and typical result volume. |
| **Sort & Ranking Options** | Default sort (Relevance, Newest, Price) and user-selectable sort modes. |
| **Latency Profile** | Whether filtering is instant client-side or async server-side requiring debounce/apply. |
| **Responsive Targets** | Desktop sidebar/top-bar layout and mobile filter sheet behavior. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Dataset & Facet Schema": "<Searchable fields, filter types (multi-select, r>",
  "Sort & Ranking Options": "<Default sort (Relevance, Newest, Price) and user>",
  "Latency Profile": "<Whether filtering is instant client-side or asyn>",
  "Responsive Targets": "<Desktop sidebar/top-bar layout and mobile filter>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Structure Search Bar, Autocomplete, and Scope
  - Place a prominent search input with clear example hint text (e.g., 'Search by name, SKU, or tag') and an instant clear ('X') button.
  - Add debounced (200-300ms) typeahead suggestions or recent searches when helpful.

### Step 2: Design Facet Controls & Result Count Previews
  - Order facets by frequency of use; collapse secondary facets by default and truncate long option lists (> 6-8 items) with 'Show more' or inline facet search.
  - Display dynamic counts next to each facet option to prevent blind trial-and-error.

### Step 3: Specify Applied Filter Chips & Sort Controls
  - Render one removable chip per active filter (e.g., 'Status: Active x') plus a 'Clear all' link when >= 2 filters are active.
  - Separate Sort dropdown clearly from Filter controls and display total matching results ('Showing 42 of 310 items').

### Step 4: Design Mobile Filter Drawer & Apply Semantics
  - On mobile, trigger a bottom sheet or full-height drawer showing active filter count on the trigger button ('Filters (3)').
  - Provide a sticky footer with 'Reset' and live-counted 'Show 42 results' CTA.

### Step 5: Build Zero-Result Recovery & Query Resilience
  - When 0 results match, show which query and filters produced the empty set, offer one-click filter relaxation, and suggest popular/related items.
  - Support typo tolerance and highlight matched terms in result snippets.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Debounce Window: 200-300ms for live search/typeahead; immediate optimistic chip state with subtle loading bar on list.
- Facet Option Cap: Show top 5-7 options per facet before 'Show more' or in-facet search box.
- URL State Rule: Every filter, query, sort, and page offset must serialize to URL query params for back-button and link-sharing integrity.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Resetting the entire page scroll or wiping other active filters when a user toggles one checkbox.
- [!] Forcing users to click 'Apply' on desktop checkboxes when instant filtering is expected, or firing 10 redundant API calls while dragging a price slider.
- [!] Showing a blank white area on zero results without telling the user which active filter caused the mismatch.

### Verification Checklist
- [ ] Search & faceted filter layout spec for desktop and mobile drawer.
- [ ] Applied filter chip bar, result counter, and sort control specification.
- [ ] Zero-result recovery state with one-click filter relaxation and typo fallback.
- [ ] URL state synchronization and keyboard accessibility checklist.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-search-filter-faceted-ux.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-search-filter-faceted-ux` (Windows) or `~/.gemini/config/plugins/uxd-search-filter-faceted-ux` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-search-filter-faceted-ux/` into `.agents/skills/uxd-search-filter-faceted-ux` or `.claude/skills/uxd-search-filter-faceted-ux`.

### Repository Layout / Cấu trúc tệp
```text
uxd-search-filter-faceted-ux/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-search-filter-faceted-ux/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
