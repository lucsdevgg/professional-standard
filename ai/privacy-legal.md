# Privacy & legal — agent rules

Executable version of `human/privacy-legal.md`. Source protocol:
Atlas `agent-pack/protocols/site-launch.md`, section 2. Practical checklist,
not legal advice.

## Prime rule

Legal text is proportional to what the project actually does and true in
every sentence. Never copy generic/template legal text across projects.
If a paragraph could move to another project unchanged, it describes
neither — rewrite from this project's real behaviour inventory.

## Step 0 — behaviour inventory (before writing anything)

Establish, from the code and configuration, not from assumptions:

- Accounts / sign-in? What personal data is stored, where?
- Uploads / user content / third-party media hosted?
- Analytics / telemetry / tracking or advertising cookies?
- Third-party services called (APIs, embeds, fonts, media providers)?
  Opt-in or automatic? What leaves the device?
- Anything sold? Company represented? Audience/owner jurisdiction?
- Generated or unvalidated content presented to users?

Unknown items are reported as unknown. Do not write legal text over an
unverified inventory.

## Rules by artifact

### Privacy notice — always

- [ ] Short, honest page matching real behaviour: what is collected, why,
      what is NOT collected. Collects nothing → say exactly that.
- [ ] External links / third-party services disclosed as leaving the site
      under third-party rules (reference: Atlas privacy page — no account,
      no own server, no telemetry/analytics, external-links caveat).
- [ ] Updated BEFORE any behaviour change goes live (analytics, new API,
      accounts). Text first, feature second — never the reverse.

### Terms of use — conditional

Required when the site has accounts, accepts uploads, or hosts third-party
media/user content: permitted use, prohibited content, ownership of
uploaded content, removal of accounts/content. Read-only static site with
none of these: no terms. Do not add terms for appearance.

Third-party integrations must be disclosed as they actually work
(reference pattern: GalaxyCut Pixabay is opt-in, fair per-user limit,
queue, own-key tutorial; keys live in server env, never in chat or code —
disclose the mechanism that exists, invent none).

### Cookie notice — conditional

Only when tracking/advertising cookies exist. No tracking → no banner
("just in case" banners are prohibited). Tracking added → notice and, where
law requires, real consent choice ship WITH it.

### Always-owed items

- Accessibility: contrast, keyboard reachability + visible focus, meaning
  never by colour alone, alt text on informative images,
  `prefers-reduced-motion` honoured.
- Media rights: only own/licensed material; licence terms and attribution
  followed; provenance note per asset (reference: Anti-Algorithm skill
  credits mankidev, MIT). "Found on the internet" is not a licence.
- No fake proof: no invented testimonials, ratings, user counts,
  endorsements. Real, attributable, current — or absent.
- Owner/company identification when the site represents a company or
  sells; personal projects offer truthful contact where appropriate and
  never invent a company.
- Local law check for owner + audience jurisdictions (privacy, consumer,
  sector rules for health/finance/children). Real-risk doubt → recommend a
  local professional; do not copy another site's pages as a substitute.
- Generated/unvalidated teaching content is labelled as such, never
  presented as authoritative (reference: Lia signs "collected", awaiting
  deaf/interpreter validation; generated hand images labelled in
  validation).

## Owner-decision gates — stop and ask

- Adding analytics/tracking (collects data; triggers notice/consent).
- Publishing owner identification beyond what the owner approved.
- Any legal claim you cannot verify against the behaviour inventory.

## Proof criteria — "done" definition

Done ONLY with live, visible-state evidence:

1. Privacy page (and terms, if applicable) returns 200 at the live URL and
   is linked from the site where visitors can find it.
2. Sentence-by-sentence truth check against the Step 0 inventory,
   including third-party calls actually made by the live build.
3. Absence check: no banner/terms/claims for behaviour the site lacks.
4. If behaviour changed in the same release, evidence the text shipped
   before or with it, not after.

A committed file, a template, or another project's page is not proof.

## Report format

Behaviour inventory summary, artifacts created/changed/skipped with the
proportionality reason for each skip, live URLs + status codes, truth-check
result, owner decisions pending, and anything unverified.
