# Stack Atlas

A guided questionnaire that maps the tools you use at work and draws your ecosystem: what each tool does, where it fits in your workflow, how your tools connect, and which ones your AI assistant can already reach.

**Open it:** https://atempel.github.io/stack-atlas/

Available in English and Brazilian Portuguese (switch with the flags at the top). Everything runs in your browser and your answers never leave your device. See [PRIVACY.md](PRIVACY.md).

*[Português](README.pt-BR.md)*

![Stack Atlas ecosystem map](docs/images/map.png)

## How it works

1. **Roles.** Pick what you do: project management, product, design, design ops, content and UX writing, development, QA, DevOps, architecture, data, game dev, AI and automation. Each role opens the tool categories for that area. Communication, documentation and AI assistants are asked to everyone.
2. **Tools.** In each category, mark the ones you use. You can filter, show only tools with MCP support, and add tools that are not in the catalog.
3. **Details.** For each tool: how often you use it, what for, which workflow stages it covers, and whether it's essential or something you want to replace.
4. **Connections.** The questionnaire lists pairs of your tools that have a known integration and asks whether you use it, move things by hand, or keep them apart.
5. **AI layer.** Pick which AI tools are at the center of your work and say which tools they can reach (through MCP, through an integration, or "I want to connect").
6. **Multiple maps.** Keep a map per situation (a job, a side project, a client, a team) in **My maps**: create, rename, duplicate, switch and delete them, and export a map as Markdown (a readable summary to paste into an AI chat) or JSON, export all maps as one `.zip`, and import a `.json` or `.zip` back to restore or move them.

| Questionnaire | My maps |
| --- | --- |
| ![Picking tools in a category](docs/images/questionnaire.png) | ![The My maps library](docs/images/library.png) |

At the end, the map has six tabs:

- **Ecosystem:** your AI tools in the center, each area as a block of tools, with bundled links between areas and detail when you select a tool.
- **Areas:** each area as an island with its tools, the AI layer on top, and the AI's reach drawn over them.
- **AI reach:** an orbit around your AI. The inner ring holds what it already reaches, the next one tools with MCP that are not connected yet, the outer one the rest.
- **Workflow:** areas by stage (discovery, planning, design, build, testing, release, operations, analysis, collaboration), highlighting stages with no tool.
- **Diagnosis:** overlaps, manual work that could be an integration, tools ready to connect to your AI, alternatives for tools you want to replace, and isolated tools.
- **List:** a table of everything, plus buttons to copy a Markdown summary or the raw data as JSON.

| Areas | AI reach |
| --- | --- |
| ![Areas view](docs/images/areas.png) | ![AI reach view](docs/images/ai-reach.png) |
| **Workflow** | **Diagnosis** |
| ![Workflow view](docs/images/workflow.png) | ![Diagnosis view](docs/images/diagnosis.png) |

## The catalog

- 325 tools, 42 categories, 10 areas and 12 roles.
- Each tool has a description, common uses, workflow stages, known integrations and MCP (Model Context Protocol) status, in English and Portuguese.
- MCP status: 213 tools with an official server, 90 with community servers only. For AI assistants and editors, MCP means they *connect to* other tools (MCP client).

**Where the data comes from:** web research per area in November 2026. The MCP status of 101 tools was checked again in December 2026, one search per tool. Integrations and the "popular" flag are estimates and were not verified one by one. This changes fast, so corrections are welcome (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## Privacy

- No account, no server, no cookies, no analytics.
- Maps are stored only in your browser's `localStorage`. **Delete** in My maps removes a map; export a file to back one up.
- The page declares `connect-src 'none'`, so the browser blocks any attempt to send data.
- Fonts and libraries are served by the site itself; no third-party requests.
- No integration with any tool in the catalog.

Details in [PRIVACY.md](PRIVACY.md).

## Run it locally

Nothing to install. Download the repository and open `index.html` in your browser, or serve the folder:

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

## Project structure

```
index.html                  the ready-to-use page (generated)
src/template.html           page source: questionnaire, map, styles, UI strings (pt-BR and en)
data/sources/*.json         catalog per area, in English and Portuguese (source of truth)
data/sources/cross-listings.json  existing tools that also belong to other categories
data/sources/SCHEMA.md      format of each tool entry
data/verification/*.json    MCP status corrections
data/catalog.json           merged catalog (generated)
scripts/build_catalog.py    merges areas, applies corrections, resolves integrations
scripts/build_page.py       injects the catalog into the template and writes index.html
scripts/check.py            validates the catalog and the generated files (also runs in CI)
vendor/                     d3 and fonts, self-hosted
```

After editing the catalog or the template:

```bash
python3 scripts/build_catalog.py
python3 scripts/build_page.py
```

## Publishing on GitHub Pages

1. In the repository, go to **Settings → Pages**.
2. Under **Build and deployment → Source**, choose **Deploy from a branch**.
3. Select the `main` branch and the `/ (root)` folder, then save.
4. After a minute or two, the site is live at the address shown on that page.

The `.nojekyll` file tells GitHub to serve the files as they are.

## Credits and licenses

- Code and catalog: [MIT](LICENSE), © 2026 Stack Atlas contributors.
- [d3](https://d3js.org) 7.9.0, ISC license (`vendor/LICENSE-d3.txt`).
- [Playfair Display](https://github.com/clauseggers/Playfair) and [Rubik](https://github.com/googlefonts/rubik) fonts, SIL Open Font License 1.1 (`vendor/fonts/`).
- Visual design based on the Working Illusion design system. The Working Illusion name and symbol are not covered by the MIT license.
- Tool names belong to their owners and are used only to identify them. This project is not affiliated with any of them.
