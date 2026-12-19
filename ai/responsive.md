# Responsive — agent rules

Executable version of `human/responsive.md`.

## Standard

Responsive ≠ fits. Every device size and proportion must look composed and
optimized, everything inside the visible area, mobile controls intuitive
like a professional app (reference class: CapCut for editors). A squeezed
desktop layout is a failure even with zero overflow.

## Hard rules

- Nothing essential outside the viewport, under another element, or behind
  undiscoverable horizontal scroll.
- No control over the app logo. No sound button overlapping app controls.
  (Both are recorded real failures.)
- No duplicate primary actions (recorded failure: giant duplicate bottom
  Export in GalaxyCut mobile). One clear place per primary action.
- Touch-first on mobile: no hover-only menus/actions; targets reachable by
  thumb; gestures designed, not inherited from desktop.
- Drawers/panels: open fully, scroll internally, drag down to close
  (GalaxyCut reference behaviour).
- Toolbars that cannot fit must scroll with visible affordance on both
  sides (arrows), never silently clip (GalaxyCut tablet reference).
- Sound: landing/intro/showcase only. Never inside the app. Intro pattern:
  real entry click, visible skip, sound toggle.

## Proportions to verify

Check composition (spacing, hierarchy, primary action readable), not only
breakage, at minimum:

- Phone portrait (tall ratio) and landscape.
- Tablet portrait and landscape (toolbar fit/scroll case).
- Desktop full width and a narrow/half window.
- Any size the owner actually uses, when known.

States, not just pages: drawers open, menus open, dialogs, empty states,
long content, keyboard open where relevant.

## Reduced motion

- Honour `prefers-reduced-motion: reduce`: meaning stays, movement goes.
  Replace travel/bounce/morph with instant change or short opacity fade.
  Never hide information behind an animation that no longer plays.
- Never loosen the policy because one device looks static. Recorded case:
  owner's phone requests reduced motion; sites look static there and that
  is accepted while other devices animate.
- Verify both states: animated where allowed, complete where reduced.
- Micro-transitions must explain something (what changed, origin, success).
  Nameable examples from the Atlas launch protocol: Stretching Toggle,
  Hold to Confirm, Sliding Navbar, Loading Skeleton, Button That Becomes
  Progress, Menu Born from Its Button. Decoration without function: cut.

## Proof criteria — "done" definition

Responsive work is done ONLY after verification of the visible state:

1. Screenshots or direct inspection at each proportion above, whole item
   set and open states included — not one home-page screenshot.
2. Explicit check: primary action visible/reachable; nothing over logo;
   nothing outside visible area; no duplicate primary action.
3. Reduced-motion pass recorded.
4. Real-device check when possible; owner's real-device report outranks
   emulation and code reading. If only emulation was possible, say so and
   mark real-device approval as pending — do not declare full done.

## Failure handling

If the owner reports a visual defect your emulation did not show, believe
the report, reproduce at their proportion/settings (including
reduced-motion), and fix the class of defect everywhere it occurs, not
only the reported spot.

## Report format

Sizes/proportions checked, states checked, reduced-motion result,
real-device status (verified / pending), defects found and fixed, and
anything not verified. "Optimized" without this list is not a report.
