# Catalog entry format

Each file in `data/sources/` is a JSON array of tools for one area. Each tool looks like this:

```json
{
  "id": "github",
  "name": "GitHub",
  "sub": "versionamento",
  "desc": {
    "en": "Git repository hosting, pull requests and code review.",
    "pt": "Hospedagem de repositórios Git, PRs e revisão de código."
  },
  "stages": ["build", "release"],
  "uses": {
    "en": ["Pull requests and code review", "Issues and projects"],
    "pt": ["Pull requests e code review", "Issues e projetos"]
  },
  "mcp": "oficial",
  "ai": true,
  "integrates": ["slack", "jira", "vs-code", "vercel"],
  "color": "#181717",
  "popular": true
}
```

| Field | Rules |
| --- | --- |
| `id` | kebab-case of the name, lowercase, ASCII only. Unique across all files; the same id in two files means the tool belongs to both categories. |
| `name` | The product's own name. Not translated. |
| `sub` | Category id. Must exist in `SUBS` in `src/template.html`. |
| `desc` | `en` and `pt`, up to 90 characters each. |
| `stages` | 1 to 3 of: `discover`, `plan`, `design`, `build`, `test`, `release`, `operate`, `analyze`, `collaborate`. |
| `uses` | `en` and `pt` lists of the same length and order, 4 to 6 items, up to 45 characters each. Saved answers store the index, so keep the order stable. |
| `mcp` | `oficial`, `comunidade` or `nenhum` (see CONTRIBUTING.md). Corrections in `data/verification/` take priority. |
| `ai` | `true` if the tool has relevant built-in AI features. |
| `integrates` | 2 to 6 ids of tools it really integrates with. Ids not in the catalog are ignored at build time. |
| `color` | Approximate brand color (hex). Not used by the page today. |
| `popular` | `true` if it is among the most used in its category; popular tools are listed first. |
| `mcp_check` | Optional. `true` when the MCP status was not verified by search. |

## Cross-listings

`cross-listings.json` maps existing tool ids to extra categories, for tools that belong to more than one area without a second full entry, e.g. `"figma": ["ux-writing"]`.

Category ids (`sub`) and MCP values are Portuguese words for historical reasons; they are identifiers, not UI copy.
