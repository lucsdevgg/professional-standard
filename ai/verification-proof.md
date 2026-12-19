# Verification and proof — agent rules

Scope: any claim of done/passing/fixed/published/verified. Human
companion: `../human/verification-proof.md`. Source: Atlas
`agent-pack/protocols/verification-and-evals.md` and root `AGENTS.md`
law 1 (evidence before claims).

## Rules

- NEVER claim done/passing/fixed/verified without evidence produced in
  this session and actually read. Order: identify the proving command or
  inspection → run it fresh and in full → read the output → then claim.
- "Should work", an old run, and a subagent's report are NOT evidence.
- If evidence cannot be produced, the claim is "unverified because …".
  NEVER upgrade it silently.
- MUST verify in the visible state the owner will see: live site (not
  preview), real device/viewports, rendered pages, end of the thread.
- MUST check the whole set the claim covers: every page rendered, every
  item, every relevant size/proportion, empty/loading/error states.
  One happy path does not prove "nothing else broke".
- MUST confirm last message + author + timestamp before summarizing a
  room/thread/log or declaring absence. An empty result from a wrong
  code/path/account is a failed read, not "no news".
- MUST walk one complete real cycle for loop-valued apps (poller,
  watcher, sync, scheduler): start as the owner starts it, real data
  source (not a stub), one full period, user-visible result observed.
  Shorten the period via the app's own config if needed; say what period
  was actually observed.
- MUST report checks performed, failures, assumptions, what was NOT
  checked, and which decision is the owner's — in detail, unprompted.
- MUST admit a mistake the moment it is found, fix it, re-verify the
  visible state, and only then announce completion again. No defending
  an overclaim.
- A question from the owner is not an order: answer and show the report;
  do not advance a phase or instruct anyone until the order comes.
  "Stop" ends the work immediately, with nothing left running.

## Claim → evidence table

| Claim | Evidence required | Does NOT count |
|---|---|---|
| Tests pass | test command run now, output + exit code read | "should pass", old run, subagent report |
| Bug fixed | original failure reproduced, then passing after fix | code changed, failure never re-run |
| Site works / looks right | rendered at real viewport(s), interacted, console checked | screenshot alone, static HTML reading |
| Source says X | source fetched/read this session, dated | memory of source, search snippet alone |
| Published / deployed | live URL fetched, new version marker seen | push succeeded, deploy started |
| Installer works | installed in isolated env, launched, core action done | build log, artifact exists |
| Room/thread state | last message, author, time confirmed at the end | entering the room, empty/wrong-code read |
| Accessible | keyboard path + labels/contrast measured, scope stated | automated check as full compliance |
| Nothing else broke | relevant suite/diff reviewed | the one happy path still works |

## Checklist

- [ ] Proof defined before the work, per claim
- [ ] Evidence produced fresh this session and read in full
- [ ] Visible state checked (live URL / real device / rendered page / end of thread)
- [ ] Whole set checked, not a sample presented as the set
- [ ] Proof packages cross-checked against the artifact itself
      (numbers vs measurement, images not duplicated, gates counting
      the right unit)
- [ ] Limits named: unverified items, owner-pending steps, decisions
      that are the owner's
- [ ] Status vocabulary exact: attempted vs completed, candidate vs
      proven, published vs owner-tested, DEMO vs tested

## Proof criteria and reference cases

- **v15 rejection (2026-12-17):** delivered Short + proof package checked
  against the real MP4 and owner's hearing → 3 speech amputations instead
  of caption fixes, 3-word card vs 1–2 standard, CTA reframed without
  order, inconsistent sync proof, duplicate proof images → NOT approved;
  correct parts (hook/audio/rhythm/framing) kept closed; punctual v16
  order issued. Rule: caption-text fixes go in the caption; cutting
  speech only on the owner's explicit order. Executor self-checks by
  perception but cannot hear the MP4 — reviewer must catch text errors.
- **Room read:** hyphenated code in REST path returns empty → false
  "no news". Correct read confirms count, last message, author, time
  (e.g. 678 messages, last = leader's v16 order 2026-12-17 23:33:42,
  executor silent = verified, not guessed).
- **ponte-galaxycut (2026-12-18):** robots.txt reported live; live fetch
  showed 404 (deploy failed, app in `relay/`, Vercel read repo root).
  Admitted, redeployed to correct folder, verified robots 200
  (`Disallow: /`) + relay home 200 the same night.
- **Honest status labels:** Atlas evaluation lift +0.035 over 87 judged
  pairs, below 0.05 threshold → "positive signal, unproven, not harm",
  no PDF until complete. Self-reported model identity = claim, not proof.

## Fail examples

- "Fixed" where the original failure was never re-run.
- "Live" where only the push/deploy-start was observed.
- "Responsive" from one viewport while buttons overflow the owner's phone.
- "No news" from an empty read; summary from the top of a thread.
- Announcing ready repeatedly while named items are still wrong.
