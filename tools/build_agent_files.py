#!/usr/bin/env python3
"""Write what AI agents read: a Markdown copy of every page in the sitemap, the page list, and the MCP server card.

Out: public/md/<page>/index.md, public/md/index.json, public/.well-known/mcp/server-card.json, public/.well-known/ai-catalog.json.
Served by: netlify/edge-functions/agent-markdown.js, netlify/functions/mcp.mjs, public/assets/agent-tools.js.
Run last, after every other builder. tools/check_pages.py fails when these files are older than the pages.

Run: python3 tools/build_agent_files.py
"""
import html, json, os, re, shutil
from html.parser import HTMLParser
import site_frame as f

PUB = os.path.join(f.ROOT, "public")
VERSION = "1.0.0"
PROTOCOLS = ["2026-07-28", "2025-11-25", "2025-06-18", "2025-03-26"]   # what @modelcontextprotocol/server answers
SKIP = {"svg", "script", "style", "form", "button", "nav", "canvas", "select", "input", "textarea", "noscript", "template"}
BLOCK = {"div", "section", "article", "main", "header", "footer", "aside", "figure", "figcaption", "details", "dl", "dt", "dd", "tbody", "thead", "table"}


class Markdown(HTMLParser):
    """The words of a page's <main>, as Markdown. Leaves out forms, drawings and buttons."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.line, self.skip, self.lists, self.pre, self.row, self.href, self.near = [], "", 0, [], "", None, None, False

    def flush(self, gap=True):
        t = re.sub(r"\s+", " ", self.line).strip(); self.line = ""
        t = re.sub(r"\*\*\s*\*\*", "", t).strip()
        if t:
            self.out.append(self.pre + t)
            if gap: self.out.append("")
        self.pre = ""; self.near = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.skip or tag in SKIP or "leadform" in (a.get("class") or "") or a.get("aria-hidden") == "true" or (tag == "a" and (a.get("href") or "#")[0] == "#"):
            if tag not in ("input", "img", "br", "hr", "meta", "link", "source"): self.skip += 1
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"): self.flush(); self.pre = "#" * int(tag[1]) + " "
        elif tag == "summary": self.flush(); self.pre = "### "
        elif tag == "p" and not self.lists: self.flush()
        elif tag in ("ul", "ol"): self.flush(gap=not self.lists); self.lists.append([tag, 0])
        elif tag == "li":
            self.flush(gap=False)
            if self.lists:
                self.lists[-1][1] += 1
                self.pre = "  " * (len(self.lists) - 1) + (f"{self.lists[-1][1]}. " if self.lists[-1][0] == "ol" else "- ")
        elif tag == "tr": self.flush(gap=False); self.row = []
        elif tag in ("td", "th"): self.line = ""
        elif tag == "a": self.href = a.get("href"); self.line += "["
        elif tag in ("b", "strong"): self.line += "**"
        elif tag == "br": self.line += " "
        elif tag == "span":                                  # labels side by side get a comma, a remark inside a list line a colon
            self.line += ", " if self.near else ": " if self.lists and re.search(r"[\w*)]\s*$", self.line) and not self.line.rstrip().endswith("**") else " "
        elif tag in BLOCK and not self.lists: self.flush()
        elif tag in ("div", "p"): self.line += " "

    def handle_endtag(self, tag):
        if self.skip: self.skip -= 1; return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6", "summary"): self.flush()
        elif tag == "p" and not self.lists: self.flush()
        elif tag == "li": self.flush(gap=False)
        elif tag in ("ul", "ol"):
            self.flush(gap=False)
            if self.lists: self.lists.pop()
            if not self.lists: self.out.append("")
        elif tag in ("td", "th"):
            if self.row is not None: self.row.append(re.sub(r"\s+", " ", self.line).strip().replace("|", "/")); self.line = ""
        elif tag == "tr" and self.row is not None:
            self.out.append("| " + " | ".join(self.row) + " |")
            if not getattr(self, "head", False): self.out.append("|" + " --- |" * len(self.row)); self.head = True
            self.row = None
        elif tag == "table": self.head = False; self.out.append("")
        elif tag == "a":
            i = self.line.rfind("["); t = self.line[i + 1:].strip(); h = self.href or ""
            if h.startswith("/"): h = f.DOMAIN + h
            self.line = self.line[:i] + (f"[{t}]({h})" if t and h and not h.startswith("#") else t)
            self.href = None
        elif tag in ("b", "strong"): self.line += "**"
        elif tag in BLOCK and not self.lists: self.flush()
        elif tag == "span": self.line += " "; self.near = True

    def handle_data(self, d):
        if not self.skip:
            self.line += d
            if d.strip(): self.near = False

    def text(self):
        self.flush(); t = "\n".join(self.out)
        t = re.sub(r" +([.,:;?!،؟])", r"\1", t)
        return re.sub(r"\n{3,}", "\n\n", t).strip()


def read(p): return open(os.path.join(PUB, p), encoding="utf-8").read()


def kind(path):
    p = path.removeprefix("/ar")
    if p == "/": return "home"
    if p.startswith("/case-studies/") or p == "/tech-studio-results/": return "results"
    if p in ("/about/", "/contact/", "/terms/"): return "about"
    if p in ("/creative-studio/", "/tech-studio/", "/creative-consultancy/", "/tech-studio-profile/"): return "studio"
    return "service"


def page_md(path):
    s = read(path[1:] + "index.html"); get = lambda p: html.unescape(re.search(p, s).group(1))
    title, desc = get(r"<title>(.*?)</title>"), get(r'name="description" content="([^"]*)')
    lang = "ar" if path.startswith("/ar/") else "en"
    row = dict(path=path, url=f.DOMAIN + path, title=title.removesuffix(" | dot."), description=desc, language=lang, kind=kind(path), markdown=f"/md{path}index.md")
    if path == "/": return row, read("llms.txt").strip() + "\n"          # the homepage is an interactive door; llms.txt is its content
    m = Markdown(); m.feed(re.search(r"<main[^>]*>(.*?)</main>", s, re.S).group(1))
    o = re.search(rf'hreflang="{"ar" if lang == "en" else "en"}" href="([^"]+)"', s)
    foot = [f"Source: {f.DOMAIN}{path}"] + ([f"{'Arabic' if lang == 'ar' else 'English'} page. {'English' if lang == 'ar' else 'Arabic'} version: {o.group(1)}"] if o else [])
    foot += [f"Contact dot.: {f.MAIL}, {f.PHONE_TEXT}, or book a 20-minute call: {f.BOOK}"]
    return row, m.text() + "\n\n---\n\n" + "\n\n".join(foot) + "\n"


def files():
    """Every generated file, as {path under public: text}."""
    out, rows = {}, []
    for u in re.findall(r"<loc>([^<]+)", read("sitemap.xml")):
        row, md = page_md(u[len(f.DOMAIN):]); rows.append(row); out[row["markdown"][1:]] = md
    j = lambda x: json.dumps(x, ensure_ascii=False, indent=1) + "\n"
    out["md/index.json"] = j(dict(
        contact=dict(name="dot.", email=f.MAIL, phone=f.PHONE_TEXT, booking=f.BOOK, contact_page=f"{f.DOMAIN}/contact/", location="Riyadh, Saudi Arabia",
                     languages=["Arabic", "English"], calls="20 minutes on Google Meet, Sunday to Thursday, Riyadh time", reply_time="within one working day",
                     pricing="Engagements start at 3,750 SAR per month. The exact scope and price are set after an initial conversation."),
        pages=rows))
    about = "Read-only facts about dot.: services, client results, any page as text, and contact details."
    out[".well-known/mcp/server-card.json"] = j({
        "$schema": "https://static.modelcontextprotocol.io/schemas/v1/server-card.schema.json",
        "name": "com.dot-cc/website", "title": "dot. website", "version": VERSION, "description": about, "websiteUrl": f"{f.DOMAIN}/",
        "icons": [{"src": f"{f.DOMAIN}/apple-touch-icon.png", "mimeType": "image/png"}],
        "remotes": [{"type": "streamable-http", "url": f"{f.DOMAIN}/mcp", "supportedProtocolVersions": PROTOCOLS}],
        # The fields below follow the first draft of the card (SEP-1649), which some checkers still read.
        "protocolVersion": PROTOCOLS[1], "serverInfo": {"name": "com.dot-cc/website", "title": "dot. website", "version": VERSION},
        "transport": {"type": "streamable-http", "endpoint": f"{f.DOMAIN}/mcp"}, "capabilities": {"tools": {}}, "authentication": {"required": False},
        "documentationUrl": f"{f.DOMAIN}/llms.txt"})
    out[".well-known/ai-catalog.json"] = j({"specVersion": "1.0", "entries": [
        {"identifier": "urn:air:dot-cc.com:mcp:website", "type": "application/mcp-server-card+json", "url": f"{f.DOMAIN}/.well-known/mcp/server-card.json"}]})
    return out


def main():
    out = files()
    shutil.rmtree(os.path.join(PUB, "md"), ignore_errors=True)            # only this script writes there
    for p, t in out.items():
        p = os.path.join(PUB, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(t)
    print(f"wrote {len(out)} files for agents")


if __name__ == "__main__":
    main()
