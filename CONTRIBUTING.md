# Contributing

Suggestions are welcome, especially for the catalog: missing tools, better descriptions and MCP status corrections.

## Language policy

- Everything committed to this repository (code, comments, file and folder names, docs, commit messages, issues and pull requests) is written in **English**.
- The app is bilingual: every user-facing string exists in **English (`en`)** and **Brazilian Portuguese (`pt`)**. A change that adds or edits UI copy must update both.
- Docs aimed at users have a Portuguese copy next to the English one (`README.pt-BR.md`, `PRIVACY.pt-BR.md`). Keep both in sync.
- Catalog entries carry both languages (`desc.en`/`desc.pt`, `uses.en`/`uses.pt`; see `data/sources/SCHEMA.md`).

## Suggest a tool or a correction

Open an issue with:

- the tool name and the category it belongs to (categories are listed in `src/template.html`, constant `SUBS`);
- a short description (up to 90 characters), ideally in English and Portuguese;
- for MCP status, **a link** that proves it (official repository or documentation).

## Edit the catalog directly

1. Edit the area file in `data/sources/` (format in `data/sources/SCHEMA.md`).
2. Rebuild the catalog and the page:

   ```bash
   python3 scripts/build_catalog.py
   python3 scripts/build_page.py
   ```

3. Run `python3 scripts/check.py` (the same check runs on every pull request), then open `index.html` and check it in both languages.
4. Open a pull request with the files under `data/` and the generated `index.html`.

MCP status corrections go in `data/verification/` (one JSON file per batch, shaped as `{"id": {"mcp": "oficial|comunidade|nenhum", "source": "...", "note": "..."}}`). They override the value in the area file.

## MCP criteria

- **oficial** (official): the company or project maintains an MCP server (its own organization's repository, official docs, or an official remote server). For AI assistants and editors, official support as an MCP client counts.
- **comunidade** (community): only third-party servers exist.
- **nenhum** (none): nothing found.

## Project rules

- No network calls, analytics or third-party-hosted dependencies. Everything the page uses lives in `vendor/`. See [PRIVACY.md](PRIVACY.md).
- No brand logos: icons are generic, one per category.
- The visual design follows the Working Illusion design system (Paper/Stage themes, Playfair Display and Rubik, sharp corners).
