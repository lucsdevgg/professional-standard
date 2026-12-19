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
that cannot be undone by a later, better idea. Lucas's standing rule:
an old project is not deleted in a rename pass. Rename where possible,
keep the old alive until the new one is verified, and decide the old
one's fate only with the owner's OK and the proof beside it. "Faça tudo"
(do everything) is never a blank cheque for the irreversible.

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

## Real examples

**Legacy redirects, host-conditioned (2026-12-18).** During the launch
package across all live projects, the legacies `galaxycut-ai` and
`galaxycut_repo` were made to redirect to the official GalaxyCut,
preserving path and query, and verified live with no loop. The catch was
`galaxycut_repo`: it shares the official repository (`lucsdevgg/galaxycut`),
so an unconditional redirect would have broken the official site itself.
The redirect is therefore conditioned on the host — it fires only on the
legacy hostname.

**The username rename (2026-12-16).** `lucasgabrieldevgg` became
`lucsdevgg` across GitHub and Vercel: profile repo renamed, READMEs
updated, portfolio live at the new domain with the old domain kept as an
alias, Atlas republished under the new name, avatar copied over. Two
restraints mattered: the Vercel team slug `lukepalys-projects` was
explicitly NOT renamed, on Lucas's correction, and the Instagram handle
stayed untouched. A rename is a list of things that change and things
that must not — both halves need the owner's word.

**GalaxyEdition rename (2026-12-17).** GalaxyCutAI became GalaxyEdition
everywhere, including inside the app. Repos were renamed, 36 releases
migrated, the update feed switched, the repo made public, the
coordination room notified, and only then was the old releases repo
deleted. "GalaxyCutAI" did not disappear from the world; it now names
the Shorts feature inside the separate manual editor GalaxyCut, whose
entry points were hidden with code and data preserved. Names are
reassigned deliberately, not dropped.

**English renames without deletions (2026-12-17).** The i18n queue
renamed `pausa-20` → `pause-20`, `portal-escolar-inteligente` →
`living-school`, `imagens-aleatorias` → `window`, `mentalista` →
`mentalist`, `semeador` → `sower`, `saladeagentes` → `agent-room` —
verified, nothing deleted. One name was deliberately kept:
`ponte-local`, for the collaborator's credit and fork. Projects whose
clones were blocked stayed queued for one-by-one retry with Lucas,
rather than being forced or dropped.

**Deletions, done as decisions (2026-12-18).** Six Vercel projects were
deleted at Lucas's decisions and verified gone: terrafirma-analises,
english-trainer-cebrac (both Vercel-only, no repos — storefronts with no
code home), compasso, lab-geometria, stream-z-deploy, and trophy-lucas
(a broken, unused copy of someone else's trophy project, not in the
profile README). In the same pass, `orbe-360` (private, still in
progress) and `controle-viagens-heleno` (family, manual uploads, no
repo) were left exactly as they were, by his instruction. That contrast
is the standard: delete with a decision and proof, or leave alone —
never tidy by vibes.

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

## Sources

Lucas's recorded standards and history (`MEMORY.md`,
`memory/topics/github-projects.md`): 2026-12-16 username rename,
2026-12-17 GalaxyEdition and English renames, 2026-12-18 launch package
legacies and deletions. Atlas 0.7.9 `agent-pack/protocols/site-launch.md`
(canonical URLs, redirects for old addresses).
