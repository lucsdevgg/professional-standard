# Applying the Professional Standard (for agents)

You are applying Lucas Gabriel's professional standard to a project. This
file is your entry point. The standard is a living guide; the topic files
beside this one are the rules.

## How to work

1. **Inventory first.** List what the project already has and what is
   missing, per topic. Classify before fixing: public site, app with
   accounts/uploads, API/infra, legacy, personal. The package is
   proportional to the class — never one-size-fits-all.
2. **Load only the topics that apply.** A desktop app does not need
   sitemap rules; a static site does not need installer rules.
3. **Truth over template.** Every public text (llms.txt, privacy, terms,
   meta) must describe what THIS project actually does, verified against
   its code. Copy-pasting another project's legal text is a defect, not a
   shortcut.
4. **Proof before done.** A fix is done only when the visible state proves
   it: the file responds live, the screen renders at every size, the
   installer installs. See [verification-proof.md](verification-proof.md).
5. **Owner decisions stay with the owner.** Deleting projects, buying
   domains, enabling analytics, changing canonical URLs: prepare the
   options with evidence, then ask. Never decide silently.
6. **Old things are not trash.** Legacies redirect to the official
   project; renames keep the old alive until the new is proven. See
   [project-hygiene.md](project-hygiene.md).

## Topic rules

- [site-launch.md](site-launch.md)
- [responsive.md](responsive.md)
- [language-i18n.md](language-i18n.md)
- [privacy-legal.md](privacy-legal.md)
- [desktop-release.md](desktop-release.md)
- [motion.md](motion.md)
- [writing-anti-generic.md](writing-anti-generic.md)
- [verification-proof.md](verification-proof.md)
- [project-hygiene.md](project-hygiene.md)

## Reporting

Report per project: what was missing, what changed, the live proof for each
change, and what remains an owner decision. Name what you did not verify.
Admit a mistake the moment you find it and fix it before announcing
completion again.
