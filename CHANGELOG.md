# Changelog

All notable changes to Stack Atlas. Dates are in YYYY-MM-DD.

## Unreleased

## 2026-12-06

### Added
- Map views as tabs: Ecosystem (redesigned, with the AI at the center and area blocks), Areas, AI reach (orbit), Workflow, Diagnosis and List.
- The My maps screen reopens after a page reload (`stack-atlas:screen`).
- Multiple maps: a "My maps" library to create, rename, duplicate, switch and delete maps, with local JSON export and import. Maps are stored under `stack-atlas:maps:v1`; the single map of older versions is migrated automatically. "Start over" is now "Clear this map".
- Export a map as Markdown (readable summary) or JSON (importable, now with a `readable` field), export all maps as a single `.zip` (built in the browser, no dependencies), and import `.zip` files as well as `.json`. Imports never overwrite existing maps; zip imports have size, entry-count and path safety limits.
- Link to the source code on GitHub in the header, on the start screen and under the map.
- Content area (content design, UX writing, content ops) with a new role and four categories: UX writing and microcopy, writing and editing, localization and translation, CMS and content ops. 32 new tools plus 6 existing tools cross-listed (`data/sources/cross-listings.json`).
- Repository checks (`scripts/check.py`) and a GitHub Actions workflow that runs them on every push and pull request.
- Issue templates (tool suggestion, MCP correction, bug report), pull request template, code of conduct and security policy.

### Changed
- MCP verification notes translated to English.
- The Work cycle view is now called Workflow and the Diagnostics tab Diagnosis; saved maps keep the matching tab.
- README screenshots and the social preview image show the new views.

### Fixed
- Icons in large tiles (the tool detail panel) were small and off-center.
- On phones, selecting a tool now scrolls the detail panel into view.
- The step label no longer gets cut off in the header on narrow screens.

## 2026-12-01

### Added
- First public release: guided questionnaire, 293-tool catalog in English and Brazilian Portuguese, ecosystem map, workflow view, diagnosis and list.
- Bilingual interface with a flag language switcher.
- Fully local storage, strict Content Security Policy, self-hosted fonts and d3.

### Changed
- Ecosystem view: areas as tinted circles, connections summarized as one band per pair of areas, individual links on selection or with "All connections".
- Category icons centered on their real shape, with a thinner, constant stroke.

### Fixed
- Vertical scrollbar on the map tabs.
