# Motion graphics: explain something, or don't move

## Why

In a Short, motion is a language for explaining, not a pack of effects.
The mother rule from Lucas's Atlas motion-cinema protocol: if removing
the motion does not hurt comprehension or the transition between ideas,
it was decoration — cut it. Professional, "cinema" motion is legible
intention plus continuity plus restraint. The AI look ("cara de IA") is
everything moving and nothing explaining: glow, particles and blobs on
every element, bounce and whoosh on every word, transitions with no
relation to the idea before or after, a beautiful chart with an invented
number, decorative text duplicating the caption while covering the face.

Writing about motion does not teach motion. Lucas's standard, set
2026-12-17, is that whoever works in this area shows it with their own
eyes: storyboard, contact sheet, or proof MP4, looked at frame by frame.
A paragraph claiming "professional" proves nothing; a rendered beat you
can pause and judge does.

## How

1. **Name the function before choosing the form.** Every motion piece
   must answer one verb: explain, compare, reveal, connect, emphasize,
   or transition an idea. No nameable function, no motion. The same rule
   covers small UI transitions: a menu that grows out of its button
   explains where it came from; a button that becomes its own progress
   bar explains that the action is running. (Atlas's site-launch protocol
   catalogues ten such nameable micro-transitions, each with a
   reduced-motion rule: meaning stays, movement goes.)
2. **One visual idea at a time.** The rest of the frame is still. A
   closed system — small palette, one typeface, same line weight, easing
   and rhythm through the whole video — reads as a designed language;
   a new style per scene reads as a template pack.
3. **Anchor to the spoken word.** Motion is born on the measured
   timestamp of the word it explains, not on a round second. A number
   graphic starts on the word that says the number. Captions follow the
   same discipline: 1–2 words at a time, appearing at measured speech
   start (proof: median ≤100 ms, p90 ≤200 ms, no cut inside a word).
4. **Hold for reading, then visual silence.** Text stays at least as long
   as it takes to read; the pause between strong moments is what makes
   them strong. The resting frame should compose like a poster.
5. **Real material is the anchor.** Face, photo, document, map, screen.
   Graphics comment on reality; they do not replace it with an invented
   scene. Invented data, numbers, or sources are a hard fail, zero
   tolerance.
6. **Keep it editable and deterministic.** Vector/shape/type per frame, a
   piece you can click on the timeline and adjust (text, time, position,
   style, intensity). Motion baked into an MP4 is not a professional
   tool; it is a dead render.
7. **Prove it in real material before it enters the app.** A piece joins
   the library only after proof in a real video plus the owner's
   approval, stored with its tokens, parameters, approved example, and
   limits. Twenty proven pieces beat fifty transitions.

## Real examples

**The highlight sweep proof (2026-12-17).** For Atlas 0.7.6, the motion
skill (lucsdevgg/motion 1.1.0, Video/Shorts track) shipped a visual
storyboard and a deterministic proof MP4 (1080×1920, 30 fps) of one beat,
"the number doubles": 0 ms clean text → 140 ms marker at 40% ease-out →
280 ms at 85% → 420 ms at 100% and fully stopped, held to the end of the
phrase. Only the marker moves; the text does not float or "breathe". The
slop version of the same beat — face plus glow plus particles plus zoom,
bouncing "2×", whoosh with no event, caption covered — is drawn next to
it in the protocol so the difference is visible, not asserted. Honest
status at the time: tokens v0.1 derived from public norms, not yet
approved in a real Short.

**Motion waits its turn.** In GalaxyEdition, motion graphics were
deliberately sequenced after the basics were proven: small corrections
first, then dynamic editing, UI refactoring last. When Short v15 was
rejected on 2026-12-17, motion was pushed to after the punctual v16
correction — professional, non-AI-looking, function-anchored, proven
visually first, not yet in the app. Lucas also wants to test whether
motion actually improves his videos before adopting it as standard.
That order is the standard: prove the cut, then earn the motion.

**Reference mechanisms, borrowed without identity.** The protocol's
mechanism table (hook settling in ≤15 frames, Vox-style draw-on
annotation, Kurzgesagt stagger, Wendover map flight, LEMMiNO scarcity
for grave moments) is explicit that parameters are starting points from
public guides, not measured timelines of those channels, and that the
voice always beats the preset. Borrow the mechanism; never the palette,
mascot, layout, or music that makes it recognizably theirs.

## Common mistakes

- **Effects first, function never.** Bounce/zoom/whoosh on every word;
  spring with no weight; a transition pack unrelated to the ideas.
- **Generic "cinematic":** flare, dust, floating camera with no event
  causing the move. Quick triage on three paused frames: can you point
  to the light source? Is the background generic stock? Remove the
  effect — is there still a scene? Does the camera move because
  something happened?
- **Covering the subject.** Motion over face, mouth, eyes, or caption;
  essential content under the platform's buttons or caption zone
  (1080×1920 safe zone).
- **Text that leaves before the phrase ends**, or decorative text that
  repeats the caption and adds nothing.
- **Sound without an event**, or more than 3–4 motion sounds in a Short,
  competing with the voice instead of sitting under it.
- **Shipping the piece into the app on the strength of a description.**
  No real-video proof and owner approval, no library entry.
- **Ignoring reduced motion on the web.** When the visitor asks for
  reduced motion, replace travel/bounce/morph with an instant change or
  short fade; never hide information behind an animation that no longer
  plays. Lucas's own phone reports `prefers-reduced-motion: reduce`, so
  his sites look static there — accepted, as long as other devices
  animate; the policy is not loosened to make his phone move.

## Sources

Atlas 0.7.9 clone: `agent-pack/protocols/motion-cinema.md`,
`agent-pack/protocols/site-launch.md` (micro-transitions). Lucas's
recorded standards (`MEMORY.md`, `memory/topics/github-projects.md`):
motion proof 2026-12-17, v15/v16 sequencing, reduced-motion decision.
