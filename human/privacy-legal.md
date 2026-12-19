# Privacy & legal: proportional and true

The fastest way to look professional and be dishonest at the same time is
to copy a forty-page privacy policy onto a site that collects nothing. The
text claims trackers that do not exist, accounts nobody can create, and a
company that was never founded. It looks like a big company. It reads like
a lie — because it is one.

The standard here is the opposite: **legal text proportional to what the
project actually does, and true in every sentence.** The more a site
collects, hosts, or sells, the more it owes its visitors in writing. A
static site with no accounts owes honesty, not a contract.

This chapter is a practical guide, not legal advice.

## Privacy notice: always, and matching reality

Every site gets a short, honest privacy page that matches its real
behaviour: what is collected, why, and what is not collected. If nothing is
collected, say exactly that, plainly.

Consider a static documentation site — no account, no server of its own,
no telemetry, no analytics. Its privacy page says precisely that,
plus the one true caveat: external links lead to third parties under their
own rules. Nothing more, because nothing more happens. Its meta description
carries the same truth: "no account, no server of its own, no telemetry,
no analytics."

When behaviour changes, the page changes first: update the notice *before*
the change goes live, never after. Adding analytics is the classic case —
the privacy page must say so before the first visit is measured.

## Terms of use: when there is something to agree to

Terms become necessary when the site has **accounts**, accepts **uploads**,
or hosts **third-party media or user content**: who may use it, what users
may not post, who owns uploaded content, and how accounts or content can be
removed.

A read-only static site with none of these usually does not need terms.
Adding them anyway creates obligations nobody reads and claims nobody can
honour. Proportional means some projects get terms and some honestly do
not — the difference is what the project does, not how serious it wants to
look.

An editor that calls an external media API, for example, has something real
to disclose: that a third-party service is involved when the person chooses
to use it, and under what limits. A media editor's Pixabay integration,
for example, can be opt-in, with a fair per-user limit, a queue, and a
bring-your-own-key tutorial — the disclosure and the behaviour are designed together, which is
the point. Whatever the mechanism, the page must describe the mechanism
that actually exists.

## Cookie notice: only with tracking

A cookie banner is required by the *tracking*, not by the website. If the
site sets no tracking or advertising cookies, do not show a banner "just in
case" — it trains visitors to click through warnings that matter elsewhere.
If tracking arrives later, the notice (and a real choice, where the law
requires consent) arrives with it, not after it.

## The rest of the proportional checklist

- **Accessibility is legal-adjacent and always owed.** Sufficient contrast,
  full keyboard reachability with a visible focus indicator, meaning never
  carried by colour alone, alt text on informative images. Accessibility is
  part of "the site works", not an extra feature — and reduced-motion
  requests are honoured, as the responsive chapter describes.
- **Image and media rights.** Publish only what the project has the right
  to use: its own work, properly licensed material, or material whose
  licence terms (including attribution) are followed. "Found on the
  internet" is not a licence. Keep a note of where each asset came from.
  Adapted material carries its credit line — for example, the
  anti-algorithm method is adapted from mankidev's work under the MIT
  License — because attribution is part of using someone's work well.
- **No fake proof.** Never publish invented testimonials, ratings, user
  counts, or endorsements. Social proof is real, attributable, and current,
  or it is not shown.
- **Owner/company data, when applicable.** If the site represents a company
  or sells something, publish the identification its market's law requires.
  A personal, non-commercial project offers a truthful way to reach its
  owner where appropriate, without inventing a company that does not exist.
- **Local laws.** Check the rules where the owner and the audience actually
  are: privacy/data-protection law, consumer rules if anything is sold,
  sector rules if content touches health, finance, or children. When a
  point carries real risk, ask a local professional instead of copying
  another site's pages.
- **Teaching content must not teach wrong.** In a sign-language teaching
  app, signs not yet validated by deaf people/interpreters are marked as
  collected and awaiting validation, and
  generated hand images are labelled as generated and in validation — never
  presented as the perfect sign. Honesty about validation state is part of
  legal-grade truthfulness wherever people learn or decide from the page.

## Never copy generic text

Two projects with different behaviour must not share the same privacy text.
If the page could move to another project unchanged, it is describing
neither. Write from the inventory of what this project actually does:
accounts? uploads? third-party APIs? analytics? cookies? Each yes adds a
true paragraph; each no may deserve one honest sentence.

## Done means verified live and true

1. The privacy page (and terms, when they exist) answers at the live
   address, linked where visitors can find it.
2. Every sentence was checked against the project's real behaviour —
   including what third-party services are actually called.
3. No banner, terms page, or claim exists for behaviour the site does not
   have.
4. Behaviour changes and text changes ship together, text first.

## Common mistakes

- **Copy-paste policy.** Claims trackers, accounts, or a company that do
  not exist.
- **Cookie banner without cookies.** Noise that teaches people to ignore
  real warnings.
- **Terms for a read-only site.** Obligations invented for appearance.
- **Analytics first, privacy page later.** The order is the violation.
- **Fake social proof.** Invented numbers are a legal problem wearing a
  marketing costume.
- **Unlabelled generated or unvalidated content** presented as authoritative,
  especially where people learn from it.
