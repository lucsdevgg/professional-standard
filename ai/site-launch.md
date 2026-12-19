# Site launch — agent rules

Executable version of `human/site-launch.md`.

## Prime rule

Check everything; add only what the site's real behaviour requires. Never
add trackers, banners, or legal pages the site does not need. Never invent
features, numbers, or claims to fill a file: every statement in launch
files must be true of the live site today.

## Public URL — clean and short (blocking rule)

The public URL is part of the deliverable. Apply this before any launch
is reported as done:

- [ ] The canonical public URL is clean and short: the project's own name
      on the platform subdomain, a clean short alias (e.g. `name-lg`), or
      a custom domain approved by the owner.
- [ ] NEVER deliver or report as the final link a URL carrying a team or
      organisation suffix (e.g. `project-team-name-projects.vercel.app`),
      a preview/branch name, or a deployment hash/ID. Those are internal
      or temporary platform addresses, not the public home.
- [ ] If the ideal name is taken, do not silently accept the ugly
      platform default. Attach or propose a clean short alias
      (`name-<short-suffix>`, e.g. `name-lg`); if the alias choice affects
      the project's brand, or a custom domain is needed, that is an owner
      decision — present clean options and ask. Never buy a domain
      without explicit approval.
- [ ] Point every address reference at the clean domain only: canonical
      link and `og:url` on every page, every `<loc>` in `sitemap.xml`,
      the `Sitemap:` line in `robots.txt`, and any canonical reference in
      `llms.txt`. No reference may name the team-suffix, preview, or hash
      address.
- [ ] An ugly link means NOT DONE, even if the site itself works. If only
      an ugly address exists, report the launch as blocked/not done with
      the clean-alias options; do not announce it as ready.

Proof for this rule (all required):

1. The clean canonical URL itself returns 200 and serves the site.
2. `robots.txt`, `sitemap.xml`, and `llms.txt` fetched at the clean
   domain name only the clean domain.
3. Canonical/`og:url` read from the live HTML match the clean domain.
4. A search (e.g. `grep -R`) of the shipped site files for the old,
   team-suffix, preview, or hash hostname returns zero occurrences.
5. The report states the exact clean URL delivered.

## Required artifacts

- [ ] Clean, short canonical public URL (blocking rule above); no
      team-suffix, preview, or deployment-hash link delivered as final.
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
  the redirect, canonical returns 200, no loop.
- A platform subdomain (`*.vercel.app`) is a valid launch address only
  when clean and short (project name or clean short alias such as
  `name-lg`). A team-suffix, preview, or deployment-hash hostname is
  never a valid final public URL — see the blocking rule above. Custom
  domain = owner decision; do not buy or attach one without explicit
  approval. On domain move, redirect the old address and update
  canonical/`og:url`/`sitemap.xml`/`robots.txt`/`llms.txt` to the new
  clean domain.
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
  visible skip, sound toggle.

## Proof criteria — "done" definition

An item is done ONLY with live, visible-state evidence:

1. Fetch `robots.txt`, `sitemap.xml`, `llms.txt` at the **live, clean
   canonical** URL; record status codes (200) and that content matches
   the live site and names only the clean domain.
2. Open the live site at its clean canonical address (never a preview,
   team-suffix, or hash address) at phone and desktop sizes; click
   every main link; external links land where claimed.
3. Read title/meta, canonical, and `og:url` as rendered in the live HTML;
   canonical/`og:url` must equal the clean domain.
4. Search the shipped site files for the old/team-suffix/preview/hash
   hostname; proof requires zero occurrences. State the exact clean URL
   delivered. If the delivered link is ugly, the item is NOT DONE.
5. For redirects: show legacy status + target, canonical 200, no loop.

Repo presence, a green deploy, or a preview URL are NOT proof. Known
failure mode: file committed at repo root while the deployed app root is a
subdirectory, so the live site never serves it. When a live check fails,
diagnose the deploy root before rewriting the file.

## Report format

Per project: files added/changed, the exact clean canonical URL
delivered, live URLs checked with status codes, the zero-occurrence
search result for the old/team-suffix/preview/hash hostname, redirect
chain results, anything gated on an owner decision, and what was NOT
verified. Never report "done" for an unverified item, and never report
an ugly platform-generated link as the finished public URL.
