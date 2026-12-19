# Desktop release: ship an installer, not a homework assignment

## Why

A desktop app is finished for its user when a non-developer can download
one file, double-click it, and be inside the app. A source archive asks
that person to install a toolchain, resolve dependencies, and debug your
build before seeing a single screen. Lucas's verdict on source-only
delivery was short: "muito paia" (very lame, 2026-12-13). The repository
is where code lives; the release is where the product lives. Confusing
the two makes a working app look unfinished.

There is a second reason: the installer is the first honest test. Packaging
forces the questions development hides — does it start on a clean machine,
with no dev server, no cached config, no environment variables you set
months ago and forgot? If the packaged build was never installed anywhere,
nobody knows whether the app actually runs outside its author's folder.

## How

1. **Build the real artifact for each target platform.** On Windows that
   means an installer or `.exe` a user can run; on Linux an AppImage or
   equivalent package. "Clone the repo and run npm" is documentation for
   contributors, not a release.
2. **Publish it as a release, with assets attached.** The download section
   of the README points at the release page and names the file to pick.
   A release with no downloadable asset, or only a source zip, is a shell.
3. **Verify the artifact, not the build log.** Check the checksum the
   release declares, install in an isolated environment (a clean profile
   or `HOME`, not your dev account), launch it, and do the one thing the
   app exists for.
4. **Keep the update path pointed at the right place.** If the app checks
   for updates, the feed must reference the current repository and current
   name. A renamed project with an update feed still aimed at the old
   repo silently strands every installed copy.
5. **Say plainly what is not yet proven.** If the owner still has to
   download and test on their own machine, the release notes and the
   report say so. "Published" and "proven on the user's machine" are
   different claims (see `verification-proof.md`).

## Real example: GalaxyEdition v1.7.16

GalaxyEdition (Lucas's AI video editor, renamed from GalaxyCutAI on
2026-12-17) published release v1.7.16 on 2026-12-14 with four assets.
The sha512 was verified and the installer was tested in an isolated
`HOME`; the AppImage was about 111 MB. That is the shape of a real
release: named version, downloadable installers, checksum checked,
install actually exercised.

The same example shows the honest remainder. Lucas still needed to
download and test it himself, including offline transcription, which had
not closed end to end in the executor's sandbox. His installed 1.7.16
also still sent app feedback to public issues until updated — the fix
existed in the repo, but a fix in the repo does nothing for an installed
copy. When the project was renamed, 36 releases were migrated to the new
repository and the update feed was switched, so installed copies would
keep finding new versions under the new name.

A smaller example: Stillpoint's autostart is off by default, opt-in on
Linux via `./packaging/install.sh --autostart` and a settings toggle on
Windows. Packaging decisions like that belong to the installer and the
app, stated where the user installs — not buried in source code.

## Common mistakes

- **Source zip as the only download.** The user asked for an app and got
  a build exercise.
- **A release page with no assets**, or placeholder versions whose notes
  promise files that were never uploaded. In Lucas's 2026-12-17 releases
  audit, placeholder releases (for example galaxycut v7.9.0–v8.2.0) were
  flagged and left unrewritten rather than dressed up as real.
- **Testing only the dev build.** The packaged app can fail on missing
  bundled files, wrong paths, or a model/binary that only existed locally.
- **Renaming the repo and forgetting the update feed**, the download
  links, and the old release history.
- **Declaring the release done before the owner installs it.** Publish,
  verify what you can, and name the step that is still theirs.

## Sources

Lucas's recorded standards and project history (`MEMORY.md`,
`memory/topics/github-projects.md`): GalaxyEdition v1.7.16 release and
rename migration, Stillpoint packaging, 2026-12-17 releases audit.
