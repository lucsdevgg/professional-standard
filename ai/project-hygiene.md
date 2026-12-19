# Project hygiene — agent rules

Scope: legacies, renames (including language/i18n renames), redirects,
deletions, and do-not-touch boundaries. Human companion:
`../human/project-hygiene.md`.

## Rules

- MUST inventory before touching: repos, deployments, domains, update
  feeds. Classify each: official / legacy / infra / private-in-progress /
  family. The repo is the code's home; the deployment is the storefront —
  state which of the two exists before proposing any deletion.
- Legacies MUST redirect to the official project, preserving path and
  query. NEVER leave a legacy serving stale content as a second truth.
- If a legacy deployment shares the official repository, the redirect
  MUST be host-conditioned (fires only on the legacy hostname).
  An unconditional redirect in that setup loops/breaks the official site.
  Verify BOTH directions live: legacy → official, official serves normally.
- Renames: MUST keep the old alive until the new is verified in the
  visible state (live URL, correct content). Retiring the old requires
  the owner's explicit OK with the proof beside it.
- Old-language (e.g. Portuguese) projects MUST NOT be deleted in rename
  passes. Rename where possible; keep old until new verified; fate only
  with owner OK.
- A rename MUST move the invisible wiring: update feed, release history,
  download links, old-domain alias, README references, avatars.
- MUST NOT rename what the owner said to keep (team slugs, handles, names
  kept for a collaborator's credit/fork), however inconsistent it looks.
- Deleting projects, buying domains, changing canonical URLs, enabling
  analytics: owner decisions. Prepare options with evidence, then ask.
  Silence is not consent; "do everything" is not a blank cheque for the
  irreversible.
- Private in-progress and family projects: DO NOT TOUCH without the
  owner's request. Do not read family content to classify it.
- Approved deletions MUST be verified gone (404/absent) and reported
  with what each item was (repo or deployment-only).
- Provenance stays: archives labelled as archives, old-name occurrences
  in history kept as record, credits/licenses travel with adapted work.
- Canonical URLs: one address per page; the rest redirect. When moving
  to a new domain/address, set up redirects so existing links keep working.

## Checklist

- [ ] Inventory + classification done; do-not-touch list explicit
- [ ] Legacy redirects in place, path/query preserved
- [ ] Shared-repo check done; redirect host-conditioned if applicable
- [ ] Both directions verified live (legacy redirects, official serves)
- [ ] New name/domain/repo verified live before old is retired
- [ ] Owner OK obtained for retiring/deleting anything
- [ ] Wiring moved: update feed, releases, aliases, links, avatars
- [ ] Kept-names list honoured (slugs, handles, credit names)
- [ ] Deletions verified gone and reported with repo/deployment status
- [ ] Archives/provenance/credits preserved

## Proof criteria

- **Legacies:** fetch each legacy address live — permanent redirect to
  the official project, path/query preserved, no loop; fetch the
  official address and confirm it serves normally. If a legacy shares
  the official repository, the redirect is host-conditioned and both
  directions are verified.
- **Renames:** new name/domain/repo verified live with correct content
  before the old is retired; invisible wiring (update feed, release
  history, download links, aliases, references, avatars) confirmed
  moved; kept names (team slugs, handles, credit names) confirmed
  unchanged.
- **Name reassignment:** when an old name is reassigned to a different
  feature or project, entry points are updated deliberately and code
  and data are preserved unless deletion was explicitly approved.
- **Deletions:** each approved deletion verified gone (404/absent) and
  reported with what it was (repo, deployment-only, or both); private
  in-progress and family projects confirmed untouched.

## Fail examples

- Deleting the old project in the same pass that creates the new one,
  before live verification and owner OK.
- Redirect rule that also fires on the official hostname (loop).
- Rename complete on the sign, broken in the wiring (feed/alias/links).
- "Tidying" a kept name, a private project, or a family project.
- Reporting deleted/redirected without fetching the live addresses.
