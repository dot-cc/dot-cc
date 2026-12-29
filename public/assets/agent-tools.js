// Offers the four dot. tools to AI agents working inside the visitor's browser (WebMCP). Does nothing in other browsers.
// Read-only: they return page text and contact details, and never send a form. Answers come from agent-core.js.
// Chrome's current name is document.modelContext; navigator.modelContext is the earlier one.
import { TOOLS, contactText, findPages, listServices, pageFor } from "./agent-core.js";

const context = document.modelContext || navigator.modelContext;

if (context && context.registerTool && !window.dotAgentTools) {
  window.dotAgentTools = true;
  let list;
  const index = () => (list ||= fetch("/md/index.json").then((r) => { if (!r.ok) throw new Error("The page list could not be loaded."); return r.json(); }).catch((e) => { list = null; throw e; }));
  const language = { type: "string", enum: ["en", "ar"], description: "Page language: en for English (default), ar for Arabic" };
  const add = (name, properties, required, run) => {
    try {
      const done = context.registerTool({
        name, ...TOOLS[name], annotations: { readOnlyHint: true }, inputSchema: { type: "object", properties, required },
        execute: async (input) => run(await index(), input || {}),
      });
      if (done && done.catch) done.catch(() => {});
    } catch (e) { /* an older or newer browser version: the page works the same without the tools */ }
  };
  add("list_services", { language }, [], (i, a) => listServices(i, a.language));
  add("search_pages", { query: { type: "string", description: "Keywords, such as 'motor claims' or 'brand identity cost'" }, language }, ["query"], (i, a) => findPages(i, a.query, a.language));
  add("read_page", { page: { type: "string", description: "Page address or path, such as /ai-training-riyadh/" } }, ["page"], async (i, a) => {
    const page = pageFor(i, a.page);
    if (!page) return "That page is not on the public list. Use search_pages to find one.";
    const copy = await fetch(page.markdown);
    return copy.ok ? copy.text() : `The page could not be read just now. Open ${page.url} instead.`;
  });
  add("get_contact_details", {}, [], (i) => contactText(i));
}
