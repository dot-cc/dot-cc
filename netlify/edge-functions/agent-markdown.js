// AI agents that ask for Markdown get Markdown, at the same address people use.
//
// Runs only when the request's Accept header names text/markdown, so people and search engines never pass through it.
// The Markdown copies are in public/md/ (tools/build_agent_files.py). A page without a copy, such as a private client
// page, is served as usual. The file name keeps this ahead of interactive.js, which would send the homepage instead.

// Does the caller want Markdown at least as much as HTML?
export function wantsMarkdown(accept) {
  const q = (type) => {
    const part = accept.split(",").map((p) => p.trim().toLowerCase()).find((p) => p.split(";")[0].trim() === type);
    if (!part) return -1;
    const v = /;\s*q=([0-9.]+)/.exec(part);
    return v ? Number(v[1]) : 1;
  };
  const md = q("text/markdown");
  return md > 0 && md >= q("text/html");
}

export default async (request) => {
  if (request.method !== "GET" && request.method !== "HEAD") return;
  if (!wantsMarkdown(request.headers.get("accept") || "")) return;
  const url = new URL(request.url);
  let path = url.pathname.replace(/index\.html$/, "");
  if (!path.endsWith("/")) path += "/";
  if (!/^\/(?:[a-z0-9-]+\/)*$/.test(path)) return;
  const copy = await fetch(new URL(`/md${path}index.md`, url.origin));
  if (!copy.ok) return;
  const text = await copy.text();
  return new Response(request.method === "HEAD" ? null : text, {
    headers: {
      "content-type": "text/markdown; charset=utf-8",
      "vary": "Accept, User-Agent",
      "cache-control": "public, max-age=0, must-revalidate",
      "link": `<https://www.dot-cc.com${path}>; rel="canonical", </llms.txt>; rel="describedby"; type="text/plain"`,
      "x-content-type-options": "nosniff",
    },
  });
};

export const config = {
  path: "/*",
  excludedPath: ["/md/*", "/assets/*", "/api/*", "/mcp", "/.well-known/*"],
  header: { accept: "text/markdown" },
  onError: "bypass",
};
