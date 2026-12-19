# Site launch — agent rules

Executable version of `human/site-launch.md`. Source protocol:
Atlas `agent-pack/protocols/site-launch.md`.

## Prime rule

Check everything; add only what the site's real behaviour requires. Never
add trackers, banners, or legal pages the site does not need. Never invent
features, numbers, or claims to fill a file: every statement in launch
files must be true of the live site today.

## Required artifacts

- [ ] `robots.txt` at site root: allows indexable pages, points to the
      sitemap. Never use it as access control or to "hide" sensitive pages.
- [ ] `sitemap.xml` at site root: canonical public URLs only. No dead URLs,
      no duplicates, no private pages. Regenerate/update on every page
      add, move, or removal.
- [ ] `llms.txt` at site root: what the site is, who it is for, links to
      key pages with one-line honest descriptions. Factual, in sync,
      no promised-but-absent features, no marketing copy.
- [ ] Every page: unique descriptive `<title>` in the page's language, no
      keyword stuffing.
- [ ] Every page: meta description, 1–2 honest sentences. If you cannot
      write one, flag the page as unclear instead of inventing copy.
- [ ] Canonical URLs consistent (one address per page, redirects for the
      rest); logical heading order; alt text on meaning-carrying images.

## Anti-generic check for titles, meta, llms.txt

Before shipping any of these texts, ask:

1. Could this sentence move to another project unchanged? If yes, rewrite
   until it could not.
2. Is this the first, average phrasing anyone would write? If yes, replace
   it with a concrete fact about this project.
3. Does every claim cite a fact about this project? If not, cut it.

Do not invent facts to fake concreteness. Standing rules and owner
decisions always win over originality.

## Redirects and domains

- Legacy/renamed addresses redirect to the canonical one (permanent
  redirect, e.g. 308/301). No SEO work on legacies. Verify: legacy returns
  the redirect, canonical returns 200, no loop. (Reference case:
  `galaxycut-ai` and `galaxycut_repo` → `galaxycut.vercel.app`.)
- A platform subdomain (`*.vercel.app`) is a valid launch address. Custom
  domain = owner decision; do not buy or attach one without explicit
  approval. On domain move, redirect the old address.
- HTTPS everywhere. Pick `www` or non-`www` once; redirect the other.
- If a redirect shares a repo with the canonical site, condition it on the
  host so the canonical site does not redirect to itself.

## Speed

- [ ] Fast on a mid-range phone, real mobile connection, throttled test.
- [ ] Images sized to display size and compressed; fonts subset/system/
      self-hosted; JS only what the page needs.
- [ ] No layout shift: reserve space for images, embeds, late blocks.
- [ ] Re-check after every launch, not only the first.

## Owner-decision gates — stop and ask

- Analytics: never add by default. It collects visitor data and triggers
  privacy/cookie obligations. Owner decides; privacy page updates *before*
  analytics switches on.
- Search Console: low-risk, usually worth it, still the owner's account —
  connect only with approval.
- Custom domain purchase/attachment: owner decision (money/account).

## Sound placement

- Sound only on landing/intro/showcase surfaces. Never inside the app,
  never a sound button overlapping app controls. Intros: real entry click,
  visible skip, sound toggle (reference: GalaxyCut intro).

## Proof criteria — "done" definition

An item is done ONLY with live, visible-state evidence:

1. Fetch `robots.txt`, `sitemap.xml`, `llms.txt` at the **live** URL;
   record status codes (200) and that content matches the live site.
2. Open the live site (not preview) at phone and desktop sizes; click
   every main link; external links land where claimed.
3. Read title/meta as rendered in the live HTML.
4. For redirects: show legacy status + target, canonical 200, no loop.

Repo presence, a green deploy, or a preview URL are NOT proof. Known
failure mode: file committed at repo root while the deployed app root is a
subdirectory (`ponte-galaxycut`: app in `relay/`), so the live site never
served it. When a live check fails, diagnose the deploy root before
rewriting the file.

## Report format

Per project: files added/changed, live URLs checked with status codes,
redirect chain results, anything gated on an owner decision, and what was
NOT verified. Never report "done" for an unverified item.
