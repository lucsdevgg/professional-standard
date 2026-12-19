# Atlas entry proposal — professional-standard

Prepared, not published. This folder proposes how the guide enters Atlas
(https://atlas-lg.vercel.app) once the guide repo is public. The N Agent
reviews and publishes; nothing here has been merged into Atlas.

## Proposal

1. **Catalog entry** `professional-standard` (type: protocol), pointing to
   the guide repo as the full source, with the distilled protocol in
   `protocol-professional-standard.md` (this folder) as the pack copy.
2. **Formation links:** design-ux (responsive, motion), devops-deploy
   (site launch, desktop release), writing-communication (anti-generic).
3. **Sources registry:** add the guide repo URL as a source, credited to
   Lucas Gabriel; anti-algorithm section keeps its mankidev MIT credit.
4. **llms.txt line** in Atlas: one line naming the standard and the repo.
5. **Version bump** per Atlas release process, with changelog entry in
   Unreleased until the owner releases.

## Why a distilled protocol, not the whole guide

Atlas is the orientation layer: an agent reads the protocol, learns the
standard exists, the non-negotiables, and where the full text lives. The
guide repo is the deep source that keeps growing without bloating the
pack. Same pattern as formations pointing to credited skills.

## Owner decisions before publishing

- Repo name confirmed: `professional-standard` (Lucas, 2026-12-19).
- Whether the Atlas catalog calls it protocol or formation.
- Release timing alongside the next Atlas version.
