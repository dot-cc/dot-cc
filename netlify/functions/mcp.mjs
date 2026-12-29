// The dot. website as an MCP server, at https://www.dot-cc.com/mcp
//
// Read-only: AI agents can list services, search pages, read a page and get the contact details. Nothing here sends,
// saves or changes anything. Content comes from public/md/ (tools/build_agent_files.py). The card that announces it is
// public/.well-known/mcp/server-card.json. The same four tools run in the browser: public/assets/agent-tools.js.
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import * as z from "zod/v4";
import index from "../../public/md/index.json" with { type: "json" };
import card from "../../public/.well-known/mcp/server-card.json" with { type: "json" };
import { TOOLS, contactText, findPages, listServices, pageFor } from "../../public/assets/agent-core.js";

const MAX_BODY = 64 * 1024;
const reply = (text, isError) => ({ content: [{ type: "text", text }], ...(isError && { isError: true }) });
const annotations = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };
const language = z.enum(["en", "ar"]).optional().describe("Page language: en for English (default), ar for Arabic");

const handler = createMcpHandler(({ requestInfo }) => {
  const server = new McpServer({ name: card.name, title: card.title, version: card.version }, { instructions: card.description });
  const add = (name, inputSchema, run) => server.registerTool(name, { ...TOOLS[name], annotations, inputSchema: z.object(inputSchema) }, run);
  add("list_services", { language }, async (a) => reply(listServices(index, a.language)));
  add("search_pages", { query: z.string().min(2).max(200).describe("Keywords, such as 'motor claims' or 'brand identity cost'"), language },
    async (a) => reply(findPages(index, a.query, a.language)));
  add("read_page", { page: z.string().max(300).describe("Page address or path, such as /ai-training-riyadh/") }, async (a) => {
    const page = pageFor(index, a.page);   // only pages on the public list can be read
    if (!page) return reply("That page is not on the public list. Use search_pages to find one.", true);
    const copy = await fetch(new URL(page.markdown, requestInfo.url));
    return copy.ok ? reply(await copy.text()) : reply(`The page could not be read just now. Open ${page.url} instead.`, true);
  });
  add("get_contact_details", {}, async () => reply(contactText(index)));
  return server;
}, { responseMode: "json" });

// Public and read-only, with no sign-in or cookies, so every origin may call it.
const cors = {
  "access-control-allow-origin": "*", "access-control-allow-methods": "POST, OPTIONS", "access-control-max-age": "86400",
  "access-control-allow-headers": "content-type, accept, mcp-protocol-version, mcp-method, mcp-name, mcp-session-id",
};

export default async (request) => {
  if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
  if (request.method !== "POST") return new Response("This address is for AI agents (MCP). The website is https://www.dot-cc.com/\n", { status: 405, headers: { ...cors, allow: "POST, OPTIONS" } });
  const body = await request.text();
  if (body.length > MAX_BODY) return new Response(null, { status: 413, headers: cors });
  const response = await handler.fetch(new Request(request.url, { method: "POST", headers: request.headers, body }));
  const out = new Response(response.body, response);
  for (const [k, v] of Object.entries(cors)) out.headers.set(k, v);
  return out;
};

export const config = { path: "/mcp", rateLimit: { windowLimit: 60, windowSize: 60, aggregateBy: ["ip", "domain"] } };
