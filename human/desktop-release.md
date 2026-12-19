# Desktop release: ship an installer, not a homework assignment

## Why

A desktop app is finished for its user when a non-developer can download
one file, double-click it, and be inside the app. A source archive asks
that person to install a toolchain, resolve dependencies, and debug your
build before seeing a single screen. The repository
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

## Worked example: a desktop editor release

Consider a desktop video editor publishing a versioned release with four
downloadable assets. The sha512 checksum is verified and the installer is
tested in an isolated `HOME`; the Linux package is a single self-contained
file. That is the shape of a real release: named version, downloadable
installers, checksum checked, install actually exercised.

The same example shows the honest remainder. Until the owner downloads and
tests the release on the target machine — including any offline feature
that could not be exercised end to end in a sandbox — that step is still
outstanding and is reported as such. An installed copy also keeps its old
behaviour until it updates: a fix in the repository does nothing for a
copy already installed. When a project is renamed, its release history is
migrated to the new repository and the update feed is switched, so
installed copies keep finding new versions under the new name.

A smaller example: a local-first app whose autostart is off by default,
opt-in on Linux via `./packaging/install.sh --autostart` and a settings toggle on
Windows. Packaging decisions like that belong to the installer and the
app, stated where the user installs — not buried in source code.

## Common mistakes

- **Source zip as the only download.** The user asked for an app and got
  a build exercise.
- **A release page with no assets**, or placeholder versions whose notes
  promise files that were never uploaded. In a release audit, placeholder
  releases are flagged as placeholders rather than dressed up as real.
- **Testing only the dev build.** The packaged app can fail on missing
  bundled files, wrong paths, or a model/binary that only existed locally.
- **Renaming the repo and forgetting the update feed**, the download
  links, and the old release history.
- **Declaring the release done before the owner installs it.** Publish,
  verify what you can, and name the step that is still theirs.

