# Site launch: the invisible foundation

A site can be beautiful and still be invisible. Search engines guess what it
is, AI assistants cite it wrong, and a shared link shows a blank title. The
launch foundation fixes that with four small, truthful files and honest page
metadata. It is invisible when it works. Its absence is what people notice.

Rule of thumb: **check everything, add only what the site's real behaviour
requires.** A checklist is not a licence to
add trackers, banners, or pages the site does not need.

## The public URL is part of the product

A clean, short public URL is part of the standard, not a cosmetic extra.
It is the address people copy, share, bookmark, and judge before the page
even loads. A site that works perfectly behind an ugly platform-generated
address is not finished.

Never deliver, as the final public link, an address carrying a team or
organisation suffix (for example `project-team-name-projects.vercel.app`),
a preview or branch name, or a deployment hash. Those are internal or
temporary addresses the platform generated for its own bookkeeping; they
are not the project's public home, and presenting one as the finished link
makes the project look unfinished no matter how good the page behind it is.

If the ideal name is already taken, do not accept the ugly default. Choose
a clean, short alias instead — a brief suffix that still reads as the
project's own name, such as `name-lg` — or use a custom domain, which is
the owner's decision. Short and clean beats exact-but-cluttered.

Everything that names the site's address must point at that one clean
domain: the canonical link and `og:url` on every page, every `<loc>` in
`sitemap.xml`, the `Sitemap:` line in `robots.txt`, and any canonical
reference in `llms.txt`. If any of them still names the team-suffix,
preview, or hash address, search engines and shared links will keep
teaching people the wrong address.

**An ugly link means not done.** Fix the alias first, verify the clean
address serves the site, and only then announce the launch.

## The four files

### `robots.txt` — directions for crawlers

It lives at the site root, allows the pages that should be indexed, and
points to the sitemap. It is a request to crawlers, not access control:
never use it to "hide" a sensitive page.

A public documentation site can say it plainly:

```text
# This site is public and meant to be read by agents and humans alike.
User-agent: *
Allow: /

Sitemap: https://example.com/sitemap.xml
```

### `sitemap.xml` — the canonical list

The sitemap lists the canonical public URLs — one address per page. No dead
URLs, no duplicates, no private pages. Regenerate or update it whenever
pages are added, moved, or removed; a sitemap pointing at yesterday's site
teaches search engines the wrong map.

### `llms.txt` — the summary AI assistants read

A short plain-text/Markdown summary at the root: what the site is, who it is
for, and links to its key pages, so AI assistants and agents can understand
and cite it correctly. Keep it factual and in sync with the real site. It is
a summary, not marketing copy, and it must never promise features that do
not exist.

A well-formed `llms.txt` opens with what the site is, its version, and
where to start — then links its key sections, each with a one-line honest
description. An agent landing cold can orient itself from that file alone.

### Title and meta description — the face in search and shares

Every page gets a unique, descriptive `<title>` in the page's own language,
without keyword stuffing, and a meta description of one or two honest
sentences a person can judge from a search result. If a page cannot be
described honestly in two sentences, the page itself is probably unclear.

Write these like a person, not a template. The anti-generic rule applies
here too: if the sentence could move to another project unchanged, rewrite
it until it could not. "The best platform for your needs" describes nothing.
"Documentation privacy: no account, no server, no telemetry" describes
exactly one page in the world.

## Legacy addresses redirect; they do not compete

When a project moves or gets renamed, the old address should send people to
the official one — not sit there competing with it in search results.

Worked example: two legacy sites for the same editor redirect (308) to the
official address, with no SEO work on the legacies and no redirect loop.
One canonical home, every old link still landing somewhere true.

The same logic applies to domains: a platform subdomain such as
`*.vercel.app` is fine to launch on **only when it is clean and short** —
the project's own name, or a clean short alias such as `name-lg`. A
platform address carrying a team suffix, preview name, or deployment hash
is never the final public link (see "The public URL is part of the
product" above). A custom domain is a deliberate owner decision, not an
automatic step — and when it happens, the old address redirects to the
new one so existing links keep working. HTTPS works everywhere; the
`www`/non-`www` choice is made once and the other variant redirects to it.

## Speed is part of launch, not an afterthought

- Pages load fast on a mid-range phone on a real mobile connection, not
  just on the developer's machine. Test with throttling.
- Images are sized for how they are displayed and compressed; fonts are
  subset, system, or self-hosted where that keeps the build and the load
  honest. Self-hosting fonts, for example, removes a build-time dependency
  on an external fetch.
- No layout jumps while loading: reserve space for images, embeds, and
  late-loading blocks so content does not move under the reader's finger.
- Check speed again after every launch, not only before the first one.
  Regressions creep in one "small" addition at a time.

## Search Console yes, analytics only by decision

Search Console (or the equivalent webmaster tool) is low-risk and usually
worth connecting: it shows how search engines see the site and flags
indexing problems. It observes search engines, not visitors.

Analytics is the owner's decision, never a default. Adding it means
collecting visitor data, which then requires a privacy notice that says so,
possibly a cookie notice, and a real reason to look at the numbers. A site
that collects nothing should not add analytics just because a checklist
mentions it. If the owner later chooses analytics, update the privacy page
*before* switching it on.

## Sound belongs to the showcase, not the tool

Sounds live on landing pages and initial screens — the showcase — never
inside the app itself, and never on a button that overlaps the app's own
controls. An editor intro can have a skip and a sound toggle on entry; the
editor inside stays quiet so the person can work.

## Done means verified live

A launch item is done only when the file answers at the live address and
describes the live site. Not when it exists in the repo. Not when the deploy
says "success".

Worked example: a relay service's `robots.txt` fails to deploy because the
app lives in a subdirectory while the platform looks at the repository
root. The file exists; the live site does not serve it. It is only done
after redeploying and verifying the live URL returns 200.

Before announcing:

1. Open the live site at its clean canonical address — not a preview,
   team-suffix, or hash address — on a phone and a desktop. If the only
   address available is an ugly platform-generated one, the launch is not
   done yet.
2. Click every main link; check external links go where they claim to go.
3. Fetch `robots.txt`, `sitemap.xml`, and `llms.txt` at the clean live
   address, and confirm the canonical link, `og:url`, sitemap entries,
   and the `robots.txt` `Sitemap:` line all name that same clean domain —
   with no occurrence of the old or platform-generated address left.
4. Read the title and description as they would appear in a search result
   or a shared link.

## Common mistakes

- **Delivering the platform's generated address as the final link.** A
  team-suffix, preview, or deployment-hash URL says "unfinished" before
  the page loads. Attach a clean, short alias (or a custom domain, by the
  owner's decision), point canonical/`og:url`/sitemap/`robots.txt` at it,
  and only then call the launch done.
- **Copy-pasting another project's files.** A `llms.txt` or meta description
  that describes a different product is worse than none: it teaches
  machines a lie with confidence.
- **Promising features in `llms.txt` that do not exist yet.** Summaries must
  describe the site that is live today.
- **Leaving legacy sites competing.** Two addresses claiming to be the
  product split search results and confuse people. Redirect the old one.
- **Declaring done from the repo.** The repo is the house of the code; the
  live site is the showcase. Verify the showcase.
- **Adding analytics because a checklist said so.** Collecting data is a
  decision with legal consequences, not a launch ritual.
