# Desktop release — agent rules

Scope: delivering or publishing a desktop application (Windows/Linux;
APK when the project targets it). Human companion:
`../human/desktop-release.md`.

## Rules

- MUST ship a runnable artifact per target platform: installer/`.exe` on
  Windows, AppImage or equivalent package on Linux.
- NEVER present source code, a source archive, or "clone and build"
  instructions as the final download for end users. Source instructions
  belong in a separate contributor section.
- MUST attach the artifacts as release assets; a release with zero
  downloadable assets is not a release.
- MUST make the download path findable: README download section links the
  release and names which file a user on each platform should pick.
- MUST verify the published artifact: checksum matches the declared hash
  (e.g. sha512), install exercised in an isolated profile/`HOME`, app
  launches, and the core action of the app is performed once.
- MUST keep the auto-update feed pointed at the current repository/name
  after any rename; migrate release history or state explicitly why not.
- MUST NOT invent release notes, assets, or versions. Placeholder or
  mismatched releases are flagged to the owner, not rewritten into
  plausible fiction.
- MUST state what remains unproven (e.g. owner has not yet installed on
  their machine; a feature not closed end to end in the sandbox) instead
  of upgrading "published" to "proven".

## Checklist

- [ ] Artifact built for each target platform (installer/`.exe`, AppImage…)
- [ ] Release created with a real version and all assets attached
- [ ] Checksum of the published file verified against the declared hash
- [ ] Installed in an isolated environment and launched
- [ ] Core user action performed in the installed build
- [ ] README download section points at this release, per-platform file named
- [ ] Update feed targets the current repo/name
- [ ] Known gaps written down (owner test pending, unproven features)
- [ ] No secrets, tokens, or local-only paths inside the artifact or notes

## Proof criteria

A desktop release counts as delivered only with all of:

1. A public (or owner-visible) release URL with named, downloadable assets.
2. Checksum verification output for at least the primary artifact.
3. Evidence of install + launch in an isolated environment (command output,
   screenshot, or log) — a successful build log alone does not count.
4. The explicit list of what was NOT verified on the owner's real machine.

Worked shape of a proof report: version, asset count, sha512 verified,
installer tested in an isolated `HOME`, package size stated; owner
download/test and any feature not yet closed end to end listed as
pending, reported as such. On a rename, release history is migrated and
the update feed switched before the old name is retired.

## Fail examples

- "Release published" where the only asset is `Source code (zip)`.
- Installer built but never installed anywhere; first real install is the
  owner's, unannounced.
- Repo renamed, update feed still pointing at the old project.
- Release notes describing features that exist only in the repo, not in
  the shipped build (an installed copy does not receive repo fixes).
