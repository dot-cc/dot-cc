# dot-cc

Source for [www.dot-cc.com](https://www.dot-cc.com), auto-deployed to Netlify from the `main` branch.

## Rebuild the pages

Run from `tools/`, in this order: `build_service_pages.py`, `build_info_pages.py`, `apply_look.py`, `fix_case_source.py`,
`build_agent_files.py`, then `check_pages.py`, which must report 0 problems before a pull request.

## For AI agents

- Every page in the sitemap has a Markdown copy in `public/md/`, served at the page's own address when a request asks for `text/markdown`.
- `/mcp` is a read-only MCP server (`netlify/functions/mcp.mjs`), announced in `/.well-known/mcp/server-card.json`.
- The same four tools are offered to agents in the browser (`public/assets/agent-tools.js`).
