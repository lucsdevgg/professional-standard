# Project hygiene: old things redirect, nothing vanishes silently

## Why

Projects accumulate past lives: a renamed app, a legacy deployment still
answering on an old address, a Portuguese-named repo from before the
English-first standard, a duplicate that shares the official repository.
Each old thing is either a signpost or a trap. A signpost sends whoever
arrives — a person with an old link, an installed app checking for
updates, a search engine — to the official project. A trap serves stale
content, splits the audience, or, worst of all, loops forever.

The other half of hygiene is restraint. Deleting is the one operation
that cannot be undone by a later, better idea. The standing rule: an old
project is not deleted in a rename pass. Rename where possible, keep the
old alive until the new one is verified, and decide the old one's fate
only with the owner's OK and the proof beside it. A broad instruction to
"do everything" is never a blank cheque for the irreversible.

## How

1. **Inventory before touching.** List what exists — repos, deployments,
   domains, update feeds — and classify each: official, legacy, infra,
   private/in-progress, family. Know which house each thing belongs to
   before moving it; professional profile, channel brand, and family
   projects are separate houses and are not mixed.
2. **Legacies redirect to the official project.** The old address keeps
   answering, but only to send people onward, preserving path and query
   so deep links still land somewhere sensible. Verify live: old URL →
   official URL, no stale content served.
3. **Mind the shared-repo loop.** If the legacy deployment is built from
   the same repository as the official one, an unconditional redirect
   rule also fires on the official address and loops forever. Condition
   the redirect on the host: only the legacy hostname redirects; the
   official hostname serves normally. Then verify both directions live.
4. **Renames keep the old alive until the new is proven.** New name,
   new repo, new domain go up and are verified in the visible state
   (see `verification-proof.md`) while the old still works. Only then,
   with the owner's explicit OK, is the old retired. This applies to
   language renames too: an old Portuguese project is renamed to English
   where possible, never deleted to make the list look clean.
5. **Move the invisible wiring with the name.** Update feeds, download
   links, release history, README references, avatars, aliases for the
   old domain. A rename that only changes the sign on the door strands
   installed copies and old links.
6. **Respect the do-not-touch list.** Private in-progress projects and
   family projects stay exactly as they are unless the owner asks.
   Deletions the owner does approve are verified gone (404 / absent),
   and reported with what each thing was — including whether it had a
   repo at all, since the repo is the code's home and the deployment is
   only the storefront.
7. **Keep provenance.** Old names in archives and history are records,
   not dirt. Historical documents stay labelled as archives; credits and
   licenses travel with adapted work.

## Worked examples

**Legacy redirects, host-conditioned.** Two legacy deployments of a media
editor are made to redirect to the official site, preserving path and
query, and verified live with no loop. The catch: one legacy deployment is
built from the same repository as the official site, so an unconditional
redirect would break the official site itself. The redirect is therefore
conditioned on the host — it fires only on the legacy hostname.

**An account rename.** A username change across code-hosting and deployment
platforms means: profile repository renamed, READMEs updated, portfolio
live at the new domain with the old domain kept as an alias, dependent
sites republished under the new name, avatar copied over. Two restraints
apply: a team slug that other things depend on is explicitly not renamed,
and a social handle that was not part of the decision stays untouched. A
rename is a list of things that change and things that must not — both
halves need the owner's word.

**An app rename.** A desktop editor is renamed everywhere, including inside
the app. Repositories are renamed, the release history is migrated, the
update feed is switched, collaborators are notified, and only then is the
old releases repository retired. If the old name is reassigned to a feature
inside a separate product, that reassignment is deliberate and documented,
with code and data preserved. Names are reassigned deliberately, not
dropped.

**Language renames without deletions.** A queue of projects named in
another language is renamed to English equivalents — each rename verified
live, nothing deleted. A name may be deliberately kept, for example to
preserve a collaborator's credit and fork. Items that cannot be processed
yet stay queued for one-by-one retry with the owner, rather than being
forced or dropped.

**Deletions, done as decisions.** In a cleanup pass, obsolete deployments
are deleted only by explicit owner decision and verified gone — including
checking whether each one had a repository at all, since a deployment-only
project is a storefront with no code home. In the same pass, a private
in-progress project and a family project are left exactly as they are.
That contrast is the standard: delete with a decision and proof, or leave
alone — never tidy by vibes.

## Common mistakes

- **Deleting the old project to celebrate the new one**, before the new
  one is verified live and the owner has said the word.
- **Unconditional redirect on a shared repo** — the official site starts
  redirecting to itself.
- **Renaming the visible name and forgetting the wiring:** update feed,
  old-domain alias, release history, download links.
- **Renaming what was told to stay** (team slug, handle, a name kept for
  a collaborator's credit) because consistency looked tidier.
- **Serving stale legacy content** instead of redirecting, splitting
  users between two versions of the truth.
- **Treating archives as clutter** and erasing provenance, credits, or
  the old-name occurrences that record where things came from.
- **Reporting a deletion without verifying it** — or deleting a
  deployment without checking whether a repo (the code's home) exists.

