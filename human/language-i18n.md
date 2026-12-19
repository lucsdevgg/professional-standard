# Language & i18n: English first, choice respected

Every app starts in English — originally and by default — and other
languages arrive through a professional first-use language menu. That is
the standard. It sounds simple; the details are where projects usually
cheat.

## Why English first

English is the working language of software: documentation, error messages,
libraries, and the widest audience all speak it. Building English-first
means the product is born ready for anyone, and translations are additions
with the same care — not an afterthought bolted onto a local-only app.

It also keeps the project's houses in order. The public site speaks
English; documents can carry Portuguese where they serve Brazilian readers.
Atlas is the reference: site in English, Portuguese only in documents such
as `README.pt-BR.md`, while the pack itself stays English.

## The first-use menu

On first use, the app presents a professional language menu — a real,
designed choice, not a tiny flag icon hiding in a corner. The person picks,
and:

- The choice is **saved** (for example in `localStorage`), so the menu does
  not greet them again on every visit.
- A **settings button** lets them change language later, at any time.
- The selector **never sits on top of the app logo**. That exact overlap
  happened once and was caught on a real phone; identity and controls do
  not fight for the same pixels.

First use means first use: do not re-ask what was already answered, and do
not bury the way back. Choice saved, change always available.

## Translations are whole, not decorative

A language option that translates the menu but leaves dialogs, errors, and
empty states in English is a broken promise. When a language ships, the
whole visible surface ships in it — including titles and meta descriptions,
which belong in the page's own language.

And write each language like a person. The anti-generic rule crosses
languages: a sentence that could move to another project unchanged is
generic in any tongue. Translate meaning and concrete detail, not word
shapes; a literal translation of a cliché is still a cliché.

## The conscious exception: when the user is the language

English-first is the default, not a religion. When a real, known user needs
another language, that need wins — consciously, and recorded as an
exception.

Real example: **Lia**, a Libras (Brazilian Sign Language) teacher app built
for Lucas's mother, is in Brazilian Portuguese on purpose. Its user is
Brazilian, the subject is a Brazilian language, and English-first would
serve nobody. The code and README stay in technical English; the product
speaks to its person. That is the difference between an exception and
sloppiness: the exception can explain itself in one sentence.

## Renames and old-language projects

Moving a project to English (or to a new name) does not license deleting
the old Portuguese project or repository in the same pass. Rename where
possible, keep the old one alive until the new one is verified live, and
decide the old one's fate only with the owner's OK and proof beside it.
Old links, old users, and old search results deserve a redirect, not a
404 — the same rule as legacy sites: `galaxycut-ai` and `galaxycut_repo`
redirect to the official GalaxyCut instead of competing with it or
vanishing.

## Done means verified in each language

Language work is done only when the visible state proves it:

1. First visit shows the language menu, designed and unobstructed.
2. Choosing a language applies it everywhere visible — menus, dialogs,
   errors, empty states, title/meta.
3. Reloading keeps the choice; the settings button changes it back.
4. The selector never overlaps the logo at any screen size.
5. Each shipped language is checked at phone and desktop proportions,
   because translated text is longer or shorter and layouts notice.

## Common mistakes

- **Selector over the logo.** Caught once on a real device; never again.
- **Asking every visit.** A choice that is not saved is not a choice, it is
  a toll booth.
- **No way back.** First-use menu without a settings button traps people in
  a misclick.
- **Half-translated surfaces.** Menus translated, errors forgotten.
- **Deleting the old-language project during the rename.** Keep it until
  the new one is verified; fate decided with proof and the owner's OK.
- **Treating the exception as the rule.** Lia is Portuguese because its
  user is; that does not make every app Portuguese by default — and the
  reverse is also true: the default never overrules a known real user.
