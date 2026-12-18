---
name: uxd-search-filter-faceted-ux
description: >-
  Use when: Designing e-commerce catalogs, SaaS directories, log viewers, or knowledge-base search interfaces. Designs responsive search and faceted filtering experiences with instant feedback, removable filter chips, result counts, and zero-result recovery paths. Produces: Search & faceted filter layout spec for desktop and mobile drawer. | Kích hoạt khi cần: Thiết kế tìm kiếm đa diện nhanh, thẻ lọc đang chọn và phục hồi khi không có kết quả - Thiết kế trải nghiệm tìm kiếm và lọc đa chiều (faceted search) với phản hồi tức thì, thẻ bộ lọc dễ gỡ bỏ, đếm số lượng kết quả và lối thoát hữu ích khi kết quả bằng không..
---

# Fast Faceted Search, Applied Filter Chips, and Zero-Result Recovery (Thiết kế tìm kiếm đa diện nhanh, thẻ lọc đang chọn và phục hồi khi không có kết quả)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-search-filter-faceted-ux`
> **VI Summary:** Thiết kế trải nghiệm tìm kiếm và lọc đa chiều (faceted search) với phản hồi tức thì, thẻ bộ lọc dễ gỡ bỏ, đếm số lượng kết quả và lối thoát hữu ích khi kết quả bằng không.

## 1. When to Use / Khi nào kích hoạt
- Designing e-commerce catalogs, SaaS directories, log viewers, or knowledge-base search interfaces.
- Fixing slow or confusing filter sidebars where users lose track of active constraints or hit dead-end empty pages.
- Optimizing mobile filter drawers and URL-shareable search states.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Keep active filters visible at all times via removable chips above the result list, paired with a single 'Clear all' action.
- Show result counts next to facet values and disable or gray out zero-count combinations before users click into dead ends.
- Synchronize search queries, active filters, and sort order with URL parameters so views are bookmarkable and shareable.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Dataset & Facet Schema** | Searchable fields, filter types (multi-select, range, date, boolean), and typical result volume. |
| **Sort & Ranking Options** | Default sort (Relevance, Newest, Price) and user-selectable sort modes. |
| **Latency Profile** | Whether filtering is instant client-side or async server-side requiring debounce/apply. |
| **Responsive Targets** | Desktop sidebar/top-bar layout and mobile filter sheet behavior. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Debounce Window: 200-300ms for live search/typeahead; immediate optimistic chip state with subtle loading bar on list.
- Facet Option Cap: Show top 5-7 options per facet before 'Show more' or in-facet search box.
- URL State Rule: Every filter, query, sort, and page offset must serialize to URL query params for back-button and link-sharing integrity.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Resetting the entire page scroll or wiping other active filters when a user toggles one checkbox.
- [!] Forcing users to click 'Apply' on desktop checkboxes when instant filtering is expected, or firing 10 redundant API calls while dragging a price slider.
- [!] Showing a blank white area on zero results without telling the user which active filter caused the mismatch.

### Verification Checklist
- [ ] Search & faceted filter layout spec for desktop and mobile drawer.
- [ ] Applied filter chip bar, result counter, and sort control specification.
- [ ] Zero-result recovery state with one-click filter relaxation and typo fallback.
- [ ] URL state synchronization and keyboard accessibility checklist.
