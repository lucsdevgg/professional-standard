# Motion — agent rules

Scope: motion graphics, transitions, and explainers in Shorts/video, and
nameable micro-transitions in web UI. Human companion: `../human/motion.md`.
Source protocol: Atlas `agent-pack/protocols/motion-cinema.md` (companion
skill lucsdevgg/motion 1.1.0, Video/Shorts track); micro-transitions from
Atlas `agent-pack/protocols/site-launch.md`.

## Rules

- MUST name the function of every motion piece before building it:
  explain, compare, reveal, connect, emphasize, or transition an idea.
  No nameable function → no motion. If removing it does not hurt
  comprehension or idea transition, cut it.
- MUST stage one visual idea at a time; everything else still or
  invisibly idle. One main motion per speech beat.
- MUST anchor motion to the measured timestamp of the spoken word it
  explains, never to a round-second grid.
- MUST hold text at least reading time; label leaving before the phrase
  ends is an error. Resting frame composes like a poster.
- MUST anchor on real material (face, photo, document, map, screen).
  NEVER invent data, numbers, sources, scenes, characters, or elements
  not requested; never alter the script's ending. Zero tolerance.
- MUST keep a closed system per video: small palette, one typeface, same
  line weight/radius/shadow/easing/rhythm. Do not mix style families
  without a reason.
- MUST keep motion deterministic and editable (per-frame vector/shape/
  type; clickable timeline piece: text/time/position/style/intensity).
  Motion baked only into an MP4 is not a professional tool.
- MUST respect the 1080×1920 safe zone: nothing essential under the
  right-side buttons or the caption; NEVER cover face/mouth/eyes/caption.
- MUST prove visually before claiming professional: storyboard, contact
  sheet, or proof MP4, inspected frame by frame with your own eyes.
  A textual description is not proof.
- A piece enters the library/app ONLY after proof in a real video plus
  owner approval, stored with tokens, parameters, approved example, and
  limits. Until then it is a candidate, labelled as such.
- Borrow reference mechanisms (parameters are starting points from public
  norms, not measured channel timelines); NEVER copy identity (exact
  palette, mascot, recognizable layout, music). The voice beats the preset.
- Web UI: every micro-transition has a name, a function, and a
  reduced-motion rule. Under `prefers-reduced-motion`, meaning stays,
  movement goes (instant change or short opacity fade); never hide
  information behind suppressed animation; never loosen the policy to
  force animation on a device that asked for less.

## Tokens (video, @30fps starting points)

- Label in 220–420 ms ease-out; graphic build 600–1200 ms; transition
  240–500 ms; exit shorter than entry.
- Stagger 40–90 ms between related items; overshoot peak ≤1.02–1.04
  (label/stamp), except an approved gaming style.
- Pattern interrupt at most every 5–8 s if speech sustains it;
  ≤3–4 motion sounds per Short, below the voice, each tied to an event.
- Hook: strong frame already at frame 0, title settles, build ≤15f,
  hold ≥ build. Highlight sweep 8–10f, hold to end of phrase.
- Caption sync gate: median ≤100 ms, p90 ≤200 ms, no cut inside a word;
  captions 1–2 words, individually editable.

## Anti-slop reject list

Glow/particles/blobs/gradients/reflections on everything · continuous
morphing with no stable object · icon style changing per scene ·
bounce/zoom/whoosh on every word · pack transitions unrelated to the
idea · pretty chart with invented number or no scale · decorative text
duplicating the caption · elements competing with face and caption ·
generic "cinematic" flare/dust/floating camera · linear robotic motion
or camera with no inertia · temporal flicker, mutating/illegible text,
broken physics, light with no pointable source, broken continuity.

30-second triage on 3 paused frames: point to the light source; is the
background generic stock; remove the effect — is there still a scene;
does the subject do something specific; does the text read aloud without
stumbling; does the camera move because something happened?

## Checklist

- [ ] Beats mapped from aligned speech; ≤1 main motion per beat
- [ ] Function named per piece; functionless pieces removed
- [ ] Style family + tokens chosen; no loose one-off values
- [ ] Anchored to word/object/safe space; no data/object/space → cut,
      caption, or owner decision, never an invented graphic
- [ ] Deterministic, editable render; light preview/cache; weak-PC limits
      respected (one heavy render at a time, memory/thread caps)
- [ ] Verified in the FINAL MP4, not the preview: sync on beat, occlusion,
      phone legibility, easing = token, sound under voice, density,
      contact sheet + hook frames inspected visually
- [ ] Status labelled honestly: candidate / proven in real video /
      owner-approved / in app

## Proof criteria

- Storyboard/contact-sheet/proof MP4 exists and was looked at; the claim
  "professional" cites frames, not adjectives.
- Sync measured against word timestamps within the caption gate above.
- Hard gates all pass: no invented data; text correct and legible on a
  phone; no face/caption occlusion; every piece has a nameable function
  and is editable; nothing outside the approved plan.
- Reference case: highlight-sweep proof 2026-12-17 — deterministic
  1080×1920/30fps MP4, marker 0→40% (140 ms)→85% (280 ms)→100% (420 ms)
  then fully stopped, held to phrase end; tokens v0.1, explicitly not yet
  approved in a real Short at that time. GalaxyEdition sequencing: motion
  only after v16 correction, proven visually before entering the app.
