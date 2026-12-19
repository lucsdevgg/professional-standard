# Responsive: beautiful at every proportion, not just fitting

"Responsive" is often treated as a checkbox: the page does not break on a
phone. That is the floor, not the standard. The standard here is stricter:
**every device size and proportion should look pretty and optimized, with
everything inside the visible area, and mobile controls as intuitive as a
professional app's.**

A layout that merely squeezes is a desktop page apologizing. A responsive
layout is the same product, composed for the screen it is on.

## Everything inside the visible area

Nothing essential may live outside the viewport, under another element, or
behind a horizontal scroll the person has to discover. The failures that
taught this rule were concrete:

- A language selector rendered on top of the app logo.
- Buttons pushed outside the visible screen.
- A giant duplicate Export button at the bottom of GalaxyCut's mobile
  editor, repeating what the toolbar already offered.

Each one "fit" in the code. None of them worked on the screen a person
actually held. Check the visible state, not the stylesheet.

## Mobile controls behave like a professional editor

For tool-like apps, the reference is a professional mobile editor such as
CapCut: controls where thumbs expect them, panels that behave like panels.
In GalaxyCut that means:

- Drawers open fully, scroll internally, and drag down to close.
- The tablet toolbar either fits or scrolls with arrows on both sides —
  never silently cut off.
- Touch targets and gestures are designed, not inherited from hover states
  that do not exist on a phone.
- No duplicate giant actions: one clear place for Export, not two competing
  ones.

The general principle travels beyond editors: if a control needs a hover,
a precise cursor, or a manual to find on mobile, it is not finished.

## Proportions, not just breakpoints

Phones are tall, tablets are squarish, laptops are wide, some windows are
half a screen. Test proportions, not only named devices. A hero that looks
composed at 16:9 can look empty or cramped at a tall phone ratio; a toolbar
that fits a tablet in landscape can overflow it in portrait.

Ask at each size: is this composed, or merely not broken? Spacing,
hierarchy, and the primary action should still read instantly.

## Motion respects the device's request

Animation is part of the identity — professional is not sterile — but when
the visitor's system asks for reduced motion (`prefers-reduced-motion:
reduce`), meaning stays and movement goes: replace travel, bounce, and
morphing with an instant change or a short opacity fade, and never hide
information behind an animation that no longer plays.

Real example: Lucas's phone reports reduced motion, so his sites look
static there. That is accepted — other devices animate, and the
accessibility policy is not loosened to make one phone prettier. Verify
both states: animated where allowed, calm and complete where reduced.

Small transitions earn their place when they explain something: what
changed, where it came from, or that the action worked. A menu that grows
from its button explains its origin; a button that becomes its own progress
indicator keeps the eyes where the action happened. Decoration that
explains nothing is noise at every size.

## Sound stays in the showcase

Sounds belong on landing pages and initial screens only — never inside the
app, and never a sound button overlapping app buttons. GalaxyCut's intro
plays horizontally on every entry with a real click, a skip, and a sound
toggle; once inside the editor, the interface is quiet. On a small screen
this matters double: every overlapping control steals space from the work.

## Verify before declaring done

Responsive work is done only after personal verification across device
sizes — the whole set, not one screenshot. The person who built it checks:

1. Phone portrait and landscape, tablet both ways, desktop, and a narrow
   desktop window.
2. Every screen/state, not only the home page: drawers open, menus open,
   dialogs, empty states, long content.
3. The primary action visible and reachable at each size; nothing over the
   logo; nothing outside the visible area.
4. Reduced-motion state: complete and understandable with movement removed.
5. On a real device when possible. Emulation is a draft; the real phone is
   the proof. Believe the owner's report from the real device over
   emulation or code reading.

Announcing "optimized" before this check is how buttons end up outside the
screen on a page already declared done.

## Common mistakes

- **Fitting instead of composing.** Shrinking a desktop layout until it
  stops overflowing, without rethinking hierarchy for the small screen.
- **Checking one size.** The phone looked fine; the tablet toolbar was cut
  off and nobody opened it.
- **Hover-dependent controls on touch.** Menus and actions that only appear
  under a cursor do not exist for thumbs.
- **Overlaps.** Selectors over logos, sound buttons over app buttons,
  floating actions over content. If two elements fight for the same pixels,
  one of them is in the wrong place.
- **Duplicate primary actions.** Two Export buttons do not make exporting
  easier; they make the interface look unsure of itself.
- **Loosening reduced-motion to look animated.** The visitor's setting is
  an instruction, not a bug.
