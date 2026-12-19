#!/usr/bin/env python3
"""Build the Professional Standard topic pages and standard site files.

Source of truth: ../../human/<topic>.md (rendered faithfully to HTML).
Generates: site/topics/<topic>.html (9), site/privacy.html,
site/llms.txt, site/robots.txt, site/sitemap.xml.
Does NOT generate site/index.html or site/assets/style.css (owned elsewhere);
pages link to ../index.html and ../assets/style.css assuming that structure.

Stdlib only. Run: python3 site/tools/build_topics.py
"""
import html
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent
HUMAN = ROOT / "human"

# Placeholder canonical domain — confirm at deploy time, then re-run.
DOMAIN = "https://professional-standard-lukepalys-projects.vercel.app"
# Assumed repo location (no git remote exists yet) — confirm before publishing.
REPO = "https://github.com/lucsdevgg/professional-standard"
LASTMOD = "2026-12-19"

# Order matches the README topic table. Descriptions are written per topic,
# describing this page only (anti-generic rule from the guide itself).
TOPICS = [
    ("site-launch", "Site launch",
     "The invisible launch foundation: truthful llms.txt, robots.txt, "
     "sitemap.xml and page meta, legacy redirects, and done-means-verified-live."),
    ("responsive", "Responsive",
     "Responsive as composition, not squeezing: every proportion pretty, "
     "everything inside the visible area, mobile controls like a pro app."),
    ("language-i18n", "Language & i18n",
     "English first by default, other languages through a first-use menu "
     "with the choice saved and changeable later in settings."),
    ("privacy-legal", "Privacy & legal",
     "Legal text proportional to what a project actually does and true in "
     "every sentence — no copied forty-page policy on a site that collects nothing."),
    ("desktop-release", "Desktop release",
     "Ship a real installer a non-developer can double-click, published as "
     "a release with assets — never source code as the only download."),
    ("motion", "Motion",
     "Motion graphics that explain something or do not move: function first, "
     "proven in real material before shipping."),
    ("writing-anti-generic", "Writing anti-generic",
     "Writing that could only belong to this project: name the generic "
     "default, then escape it through the project's own specifics."),
    ("verification-proof", "Verification & proof",
     "Done is a claim about the visible state, not about intentions: verify "
     "the live site, the real device and the rendered page before announcing."),
    ("project-hygiene", "Project hygiene",
     "Old projects redirect instead of competing, renames keep the old "
     "alive until the new is proven, and nothing vanishes silently."),
]


def inline(text: str) -> str:
    """Render inline markdown: code, links, bold, italic. Escapes HTML first."""
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def slug(text: str) -> str:
    text = re.sub(r"[`*_]", "", text).lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def md_to_html(md: str) -> str:
    """Small faithful converter for the subset used by human/*.md:
    headings, paragraphs, ul/ol with wrapped lines, blockquotes,
    fenced code, hr, tables."""
    lines = md.splitlines()
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            continue
        m = re.match(r"(#{1,6})\s+(.*)", line)
        if m:
            level, text = len(m.group(1)), m.group(2).strip()
            out.append(f'<h{level} id="{slug(text)}">{inline(text)}</h{level}>')
            i += 1
            continue
        if re.match(r"^-{3,}$", line.strip()):
            out.append("<hr>")
            i += 1
            continue
        if line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip("> ").strip())
                i += 1
            out.append(f"<blockquote><p>{inline(' '.join(buf))}</p></blockquote>")
            continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1]):
            head = [c.strip() for c in line.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            trs = "".join(
                "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                for r in rows)
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>")
            continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", line)
        if m:
            tag = "ol" if m.group(2)[0].isdigit() else "ul"
            items = []
            while i < len(lines):
                mm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", lines[i])
                if mm and (("ol" if mm.group(2)[0].isdigit() else "ul") == tag):
                    items.append(mm.group(3).strip())
                    i += 1
                elif lines[i].startswith(("  ", "\t")) and lines[i].strip() and items:
                    items[-1] += " " + lines[i].strip()  # wrapped continuation
                    i += 1
                else:
                    break
            lis = "".join(f"<li>{inline(it)}</li>" for it in items)
            out.append(f"<{tag}>{lis}</{tag}>")
            continue
        buf = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#{1,6}\s|```|>|\||\s*([-*]|\d+\.)\s|-{3,}$)", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)


def page(title: str, description: str, canonical: str, css: str,
         home: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(description, quote=True)}">
<meta property="og:url" content="{canonical}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='10' fill='%23f5c518'/%3E%3Cpath d='M10 44h44M14 44V30M24 44V36M34 44V26M44 44V36M52 44V30' stroke='%23141414' stroke-width='5' stroke-linecap='square'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{css}">
<script>
/* Apply the theme saved on the home page before first paint. */
(function(){{try{{var t=localStorage.getItem('ps-theme');
if(t)document.documentElement.dataset.theme=t;}}catch(e){{}}}})();
</script>
</head>
<body>
<header class="topbar">
<div class="wrap topbar-in">
<a class="brand" href="{home}" aria-label="Professional Standard — home">
<span class="mark" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>
<span class="brand-text">Professional<strong>Standard</strong></span>
</a>
<nav class="nav" aria-label="Main">
<a href="{home}">Home</a>
<a href="{REPO}">GitHub</a>
</nav>
</div>
<div class="ruler" aria-hidden="true"></div>
</header>
{body}
</body>
</html>
"""


def footer(privacy_href: str) -> str:
    home = "../index.html" if privacy_href.startswith("../") else "index.html"
    return f"""<footer class="footer">
<div class="ruler" aria-hidden="true"></div>
<div class="wrap footer-in">
<a class="brand brand-small" href="{home}" aria-label="Professional Standard — home">
<span class="mark" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>
<span class="brand-text">Professional<strong>Standard</strong></span>
</a>
<nav class="footer-nav" aria-label="Footer">
<a href="{home}">Home</a>
<a href="{privacy_href}">Privacy</a>
<a href="{REPO}">GitHub</a>
</nav>
<p class="footer-note">A living guide by Lucas Gabriel
(<a href="https://github.com/lucsdevgg">lucsdevgg</a>).
Licensed <a href="https://creativecommons.org/licenses/by/4.0/">CC-BY-4.0</a>.</p>
</div>
</footer>"""


def build_topics() -> None:
    (SITE / "topics").mkdir(parents=True, exist_ok=True)
    for idx, (slug_name, label, description) in enumerate(TOPICS):
        md = (HUMAN / f"{slug_name}.md").read_text(encoding="utf-8")
        h1 = re.match(r"#\s+(.*)", md).group(1).strip()
        ai_url = f"{REPO}/blob/main/ai/{slug_name}.md"
        human_url = f"{REPO}/blob/main/human/{slug_name}.md"
        prev_link = (f'<a rel="prev" href="{TOPICS[idx-1][0]}.html">'
                     f'&larr; {TOPICS[idx-1][1]}</a>') if idx > 0 else "<span></span>"
        next_link = (f'<a rel="next" href="{TOPICS[idx+1][0]}.html">'
                     f'{TOPICS[idx+1][1]} &rarr;</a>') if idx < len(TOPICS) - 1 else "<span></span>"
        body = f"""<main class="wrap prose">
<nav class="breadcrumb" aria-label="Breadcrumb">
<a href="../index.html">&larr; All topics</a>
</nav>
<article>
{md_to_html(md)}
</article>
<aside class="agent-door">
<h2>For AI agents</h2>
<p>The same standard as executable rules, checklists and proof criteria:
<a href="{ai_url}">ai/{slug_name}.md</a> in the repository.
Source of this page: <a href="{human_url}">human/{slug_name}.md</a>.</p>
</aside>
<nav class="topic-nav" aria-label="Topics">
{prev_link}
<a href="../index.html">All topics</a>
{next_link}
</nav>
</main>
{footer("../privacy.html")}"""
        out = page(f"{h1} — Professional Standard", description,
                   f"{DOMAIN}/topics/{slug_name}.html",
                   "../assets/style.css", "../index.html", body)
        (SITE / "topics" / f"{slug_name}.html").write_text(out, encoding="utf-8")
        print(f"topics/{slug_name}.html")


def build_privacy() -> None:
    body = f"""<main class="wrap prose">
<nav class="breadcrumb" aria-label="Breadcrumb">
<a href="index.html">&larr; Home</a>
</nav>
<article>
<h1>Privacy</h1>
<p>This is a static documentation site. It has no accounts, no forms, no
comments and no uploads, and it collects no personal data from visitors.</p>
<h2>What this site does not do</h2>
<ul>
<li>No analytics and no tracking of any kind.</li>
<li>No advertising and no third-party trackers or embeds.</li>
<li>No cookies.</li>
<li>No sale or sharing of visitor data — there is no visitor data to share.</li>
</ul>
<h2>What may be stored in your browser</h2>
<p>The home page lets you choose a language (English or Portuguese) and a
theme (light or dark). Those two choices are kept in your browser's
<code>localStorage</code> so the site remembers them on your next visit.
They stay on your device, are never sent to a server, and you can remove
them at any time by clearing site data in your browser.</p>
<h2>Hosting logs</h2>
<p>Like any website, the hosting provider may keep standard server logs
(such as IP address, browser type, requested page and time) for security
and operation of the service. Those logs are the host's, under the host's
own privacy terms; this site does not add its own logging on top of them.</p>
<h2>External links</h2>
<p>Pages link out to the project's repository on GitHub. Following those
links takes you to GitHub, whose privacy policy applies there.</p>
<h2>Changes</h2>
<p>If this site ever starts collecting anything — analytics included —
this page will be updated before that change goes live, not after.</p>
</article>
</main>
{footer("privacy.html")}"""
    out = page("Privacy — Professional Standard",
               "Privacy on this static documentation site: no account, no "
               "cookies, no analytics, no tracking; only standard hosting "
               "logs and an optional on-device preference.",
               f"{DOMAIN}/privacy.html", "assets/style.css", "index.html", body)
    (SITE / "privacy.html").write_text(out, encoding="utf-8")
    print("privacy.html")


def build_llms() -> None:
    topics = "\n".join(
        f"- [{label}](topics/{s}.html): {d}" for s, label, d in TOPICS)
    ai = "\n".join(
        f"- [{label} rules]({REPO}/blob/main/ai/{s}.md)" for s, label, _ in TOPICS)
    text = f"""# Professional Standard

> A living guide to shipping software that looks, reads, and behaves like a
> big company made it, without losing the project's essence. Each rule
> states a method, its rationale, and a proof criterion. This site is the
> human-readable edition; the repository holds both doors.

## For agents

Start in the repository: [ai/AGENTS.md]({REPO}/blob/main/ai/AGENTS.md)
explains how to apply the standard to a project — inventory first, load
only the topics that apply, truth over template, proof before done.
Executable rules per topic:

{ai}

## For people

The same topics explained with examples and common mistakes, on this site:

{topics}

- [Privacy](privacy.html): no account, no cookies, no analytics, no tracking

## Meta

- Author: Lucas Gabriel (lucsdevgg)
- Repository: {REPO} (human/ teaches people, ai/ instructs agents)
- License: CC-BY-4.0
- Canonical domain: to be confirmed at deploy
"""
    (SITE / "llms.txt").write_text(text, encoding="utf-8")
    print("llms.txt")


def build_robots_sitemap() -> None:
    (SITE / "robots.txt").write_text(f"""# Professional Standard — public documentation, meant to be read by
# people and agents alike.
# NOTE: domain below is a placeholder; confirm it at deploy time.
User-agent: *
Allow: /

Sitemap: {DOMAIN}/sitemap.xml
""", encoding="utf-8")
    urls = [f"{DOMAIN}/"] + [f"{DOMAIN}/topics/{s}.html" for s, _, _ in TOPICS] \
        + [f"{DOMAIN}/privacy.html"]
    entries = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{LASTMOD}</lastmod></url>" for u in urls)
    (SITE / "sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<!-- Placeholder domain {DOMAIN} — confirm at deploy time, then re-run
     site/tools/build_topics.py with the real DOMAIN. -->
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}
</urlset>
""", encoding="utf-8")
    print("robots.txt, sitemap.xml")


if __name__ == "__main__":
    build_topics()
    build_privacy()
    build_llms()
    build_robots_sitemap()
