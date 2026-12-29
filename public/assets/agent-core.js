// What the four dot. agent tools answer. Shared by the MCP server (netlify/functions/mcp.mjs) and the page (agent-tools.js).
// Every function takes the page list, public/md/index.json. Read-only.
const line = (p) => `- ${p.title}: ${p.url}\n  ${p.description}`;
const inLang = (index, lang) => index.pages.filter((p) => p.language === (lang === "ar" ? "ar" : "en"));

export function listServices(index, lang) {
  const pages = inLang(index, lang).filter((p) => p.kind === "studio" || p.kind === "service");
  return `${pages.map(line).join("\n")}\n\nPricing: ${index.contact.pricing}`;
}

export function findPages(index, query, lang) {
  const words = String(query || "").toLowerCase().match(/[\p{L}\p{N}]{2,}/gu) || [];
  const hits = inLang(index, lang)
    .map((p) => {
      const title = p.title.toLowerCase(), all = `${title} ${p.description.toLowerCase()} ${p.path}`;
      return { p, score: words.reduce((n, w) => n + (title.includes(w) ? 3 : all.includes(w) ? 1 : 0), 0) };
    })
    .filter((x) => x.score > 0).sort((a, b) => b.score - a.score).slice(0, 8);
  return hits.length ? hits.map((x) => line(x.p)).join("\n") : "No page matches. Use list_services to see everything dot. offers.";
}

export function pageFor(index, value) {
  let path = String(value || "").trim().replace(/^https?:\/\/(www\.)?dot-cc\.com/i, "").split(/[?#]/)[0];
  path = `/${path}/`.replace(/\/+/g, "/");
  return index.pages.find((p) => p.path === path);
}

export function contactText(index) {
  const c = index.contact;
  return [
    `Email: ${c.email}`, `Phone: ${c.phone}`, `Book a call: ${c.booking} (${c.calls})`, `Contact form: ${c.contact_page}`,
    `Location: ${c.location}`, `Languages: ${c.languages.join(", ")}`, `Written messages are answered ${c.reply_time}.`, `Pricing: ${c.pricing}`,
  ].join("\n");
}

// Names and descriptions, so the browser and the server always say the same thing.
export const TOOLS = {
  list_services: { title: "List services", description: "List what dot. offers companies in Saudi Arabia (brand identity, AI training, AI agents, IT project rescue, insurance systems, consulting), each with its page address, and the starting price." },
  search_pages: { title: "Search the website", description: "Search dot-cc.com pages by keyword, including 17 measured client results in insurance, payments, manufacturing and healthcare. Returns page titles, addresses and summaries." },
  read_page: { title: "Read a page", description: "Read one dot-cc.com page in full as Markdown. Use an address from list_services or search_pages." },
  get_contact_details: { title: "Get contact details", description: "Get dot.'s email, phone number, booking link for a 20-minute call, languages and reply time. This only returns the details; it does not send or book anything." },
};
