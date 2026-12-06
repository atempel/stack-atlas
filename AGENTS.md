# Instructions for AI agents

This file applies to any AI coding agent working in this repository (Claude Code, Codex, Cursor and others).

## Language
- Everything committed here is in **English**: code, comments, identifiers, file and folder names, docs, commit messages, issues and pull requests.
- The app is bilingual. Every user-facing string must exist in English (`en`) and Brazilian Portuguese (`pt`). When you add or change UI copy, update both.
- User docs have Portuguese copies (`README.pt-BR.md`, `PRIVACY.pt-BR.md`). Keep them in sync with the English files.
- People may talk to you in Portuguese. Answer in the language you are addressed in, but write repository content in English.

## Privacy is a hard requirement
- No network requests from the page: no analytics, no CDNs, no external fonts, no APIs. Dependencies live in `vendor/`.
- Keep the Content Security Policy that `scripts/build_page.py` injects (`connect-src 'none'`).
- User data lives only in `localStorage`: `stack-atlas:maps:v1` (the map library), `stack-atlas:lang` and `stack-atlas:screen`. The legacy single-map key `stack-atlas:v1` is migrated into the library on load. Changes to stored state must go through `normalizeState()` and migrate old saved data.
- Exports and imports are files made and read in the browser (Markdown, JSON, and a dependency-free `.zip`). Keep the import limits and path checks in place.

## Build
- Edit `src/template.html` and `data/sources/*.json`, never the generated `index.html` or `data/catalog.json` by hand.
- Rebuild with `python3 scripts/build_catalog.py` and `python3 scripts/build_page.py`, then commit the generated files too (GitHub Pages serves them as they are).

## Design
- Follow the Working Illusion design system already in the template: tokens in the `:root` block, Playfair Display for headings, Rubik for text, sharp corners (max radius 4px).
- No brand logos. Tool icons are generic, one per category (`CAT_ICONS`).
