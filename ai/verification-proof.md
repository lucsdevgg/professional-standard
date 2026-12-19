# Verification and proof — agent rules

Scope: any claim of done/passing/fixed/published/verified. Human
companion: `../human/verification-proof.md`. Governing law: evidence
before claims.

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

## Proof criteria — worked shapes

- **Delivered media checked against the artifact itself:** a delivered
  video plus its proof package is verified against the real file and
  the owner's hearing/viewing. Caption-text fixes go in the caption;
  cutting spoken words only on the owner's explicit order. A reviewer
  who can perceive what the producer cannot (e.g. hearing the audio)
  must catch errors in that channel. Correct parts stay closed;
  corrections are punctual, not a reopening of approved work.
- **Thread/room state:** confirm message count, last message, author,
  and timestamp at the end of the thread. An empty result from a wrong
  code/path/account is a failed read, not "no news"; silence is
  reported as verified only after a correct read.
- **Live-file claims:** fetch the live URL. If it 404s while the repo
  contains the file, diagnose the deploy root before rewriting;
  admit the miss, redeploy correctly, and re-verify live before
  re-announcing.
- **Honest status labels:** a measured result below its decision
  threshold is reported as exactly that (e.g. "positive signal,
  unproven, not harm"), with the numbers, and no deliverable that
  implies a settled verdict until the measurement completes.
  Self-reported identity (of a model, a source, a claim) is a claim,
  not proof.

## Fail examples

- "Fixed" where the original failure was never re-run.
- "Live" where only the push/deploy-start was observed.
- "Responsive" from one viewport while buttons overflow on a real phone.
- "No news" from an empty read; summary from the top of a thread.
- Announcing ready repeatedly while named items are still wrong.
