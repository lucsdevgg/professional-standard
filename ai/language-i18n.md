# Language & i18n — agent rules

Executable version of `human/language-i18n.md`.

## Default rule

- Every app is 100% English originally and by default.
- Other languages ship through a professional first-use language menu.
- Public site in English; other languages in documents where they serve
  their readers (e.g. an English site with a translated `README` beside
  the original).

## Language menu requirements

- [ ] First use presents a designed language menu (not a corner flag icon).
- [ ] Choice is saved (e.g. `localStorage`) and survives reload.
- [ ] Settings contains a button to change language at any later time.
- [ ] Selector NEVER overlaps the app logo, at any viewport size.
      (Treat as a hard gate: verify on real proportions, not only in
      code.)
- [ ] The menu does not reappear after a saved choice.

## Translation completeness

- A shipped language covers the whole visible surface: menus, dialogs,
  errors, empty states, onboarding, `<title>`, meta description (in the
  page's own language).
- Half-translated = not shipped. If a string is missing, flag it; do not
  silently fall back in a way that mixes languages on one screen without
  reporting it.
- Translate meaning and concrete detail, not word shapes. Anti-generic
  check per language: if the sentence could move to another project
  unchanged, rewrite it. Do not invent facts to fake concreteness.
- Verify layout per language at phone and desktop proportions: translated
  text length changes overflow behaviour.

## Conscious exceptions

English-first yields to a known real user whose language is the product's
language. The exception must be explainable in one sentence and recorded.

Example shape: a teaching app built for one known local user ships in
that user's language in the product by conscious exception, while code
and technical README stay English. Do not "fix" such an exception to
English-first, and do not generalize it into a non-English default for
other apps.

## Renames / old-language projects

- Never delete an old Portuguese (or old-name) project/repo during a rename
  or i18n pass.
- Rename where possible; keep the old one until the new one is verified
  live; fate of the old one only with owner OK and proof beside it.
- Old addresses redirect to the canonical new one; no competing duplicates,
  no 404 for existing links (permanent redirect, e.g. 308, verified with
  no loop).

## Proof criteria — "done" definition

Done ONLY with visible-state evidence:

1. First-visit state shows the menu, unobstructed, logo clear.
2. Selecting each shipped language applies it across the full surface
   (sample menus, a dialog, an error/empty state, title/meta).
3. Reload keeps the choice; settings button changes it.
4. Phone + desktop proportions checked per language; no overlap, no
   overflow from longer strings.
5. If an exception applies, state it and its one-sentence reason in the
   report.

Code containing translation files is not proof. A screenshot of one
translated menu is not proof.

## Report format

Default language, languages shipped, menu/save/settings behaviour verified,
exceptions with reasons, old-project handling (kept/redirected, pending
owner decision), and what was not verified.
