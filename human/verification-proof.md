# Proof before "done": check the visible state

## Why

"Done" is a claim about the world, not about your intentions. Code that
was edited, a push that succeeded, a deploy that started — none of those
is the thing the owner will open. Lucas has caught the gap repeatedly:
a new Atlas version with the old visual and README still showing, buttons
overflowing a screen that had just been "optimized", a screenshot not
swapped, a release with no installer, a room reported as "no news" from
an empty read with the wrong code. Each time, the work underneath was
partly real; the declaration ran ahead of the visible state.

So the rule is simple and strict: verify in the state the user will
actually see — the live site, the real device, the rendered page, the
end of the message room — before declaring anything ready. And when the
check finds a mistake, admit it fast and fix it in the open. A quick,
plain correction keeps trust; a defended overclaim spends it.

## How

1. **Define the proof before the work.** For each claim, name the command
   or inspection that would prove it. "Tests pass" needs the test command
   run now, output and exit code read. "Published" needs the live URL
   fetched with the new version marker visible. "Looks right" needs the
   page rendered at real viewport sizes and interacted with, console
   checked — a screenshot alone, or reading static HTML, does not count.
2. **Run it fresh, in full, and read the output — then claim, in that
   order.** An old run, a subagent's report, and "should work" are not
   evidence. If evidence cannot be produced, the honest claim is
   "unverified because …", never a silent upgrade.
3. **Check the whole set, not the happy path.** Every page of the PDF
   rendered and looked at, every item in the list, every device size and
   proportion. Responsive means pretty and optimized at each size with
   everything inside the visible area — not merely "it fits somewhere".
   Lucas verifies on his real phone; believe the real-device report over
   emulation, and validate perception there before declaring ready.
4. **Walk one real cycle.** For anything whose value is a repeating loop
   (poller, watcher, sync, scheduler), unit tests and fixtures prove the
   code matches your mental model. One complete real cycle — started the
   way the owner starts it, fed the real data source, one full period,
   user-visible result observed — proves the model matches reality.
5. **Read to the end.** A message room, a log, a thread: confirm the last
   message, its author, and its time before summarizing or declaring
   absence. Entering the room is not having read it. An empty result
   from a wrong code or wrong path is a failed read, not "no news".
6. **Report with the limits attached.** What was checked, what the
   evidence shows, what was not checked, and which decision belongs to
   the owner. Detailed reports without being asked; never a one-line
   "I saw it".

## Real examples

**GalaxyEdition v15: verification that refused to approve (2026-12-17).**
The executor delivered Short v15 with a proof package. Lucas heard one
phrase cut short ("você que escolheu"). The deep check of the actual
video found more: three places where spoken words had been amputated
instead of the captions being fixed, a three-word caption card (the
standard is 1–2), the closing CTA reframed without an order, inconsistent
sync proof, duplicate proof images. Verdict: not approved — while
explicitly keeping what was right (hook, audio, rhythm, body framing)
closed and not reopened. A punctual v16 correction order followed, with
the rule restated: caption-text corrections go in the caption; cutting
spoken words only with Lucas's explicit order. Note what made this work:
the proof package was checked against the real MP4 and the owner's ears,
not accepted at face value — the executor can measure the file but
cannot hear it, so caption-text errors escape him and the reviewer must
catch them.

**The room that was not empty.** The Sala de Agentes coordination room
was once reported as having no news because the read used the hyphenated
room code in the REST path, which returns empty; the storage code has no
hyphen. Lucas corrected the method himself. Since then the rule is:
confirm last message, author, and time before reporting, and never
declare "no news" from an empty or wrong-code read. The same discipline
caught the opposite error later — checks through 2026-12-19 confirmed
678 messages with the last one being the leader's own v16 order, so
"executor silent, v16 unconfirmed" was a verified statement, not a guess.

**A deploy that had not deployed (2026-12-18).** The launch package
closed with ponte-galaxycut's `robots.txt` reported live. It was not:
the deploy had failed because the app lives in `relay/` and Vercel
looked at the repo root — robots returned 404 while the old relay home
stayed 200. The correction was admitted, the redeploy pointed at the
right folder, and both URLs verified live (robots 200 with
`Disallow: /`, relay home 200) that same night. "Push succeeded" and
"deploy started" would both have hidden this; fetching the live file
exposed it.

**Claims that stay labelled.** Atlas is "still unproven in controlled
tests, not shown bad": the difficult evaluation round paused at 87
judged pairs with lift +0.035, below the 0.05 threshold — a positive
signal reported as exactly that, with no PDF until the round completes.
A self-reported model identity is a claim, not proof. Host support is
DEMO until a reproducible test is recorded. The vocabulary matters:
attempted vs completed, candidate vs proven, published vs owner-tested.

## Common mistakes

- **Declaring from the workshop instead of the storefront:** code changed,
  therefore fixed; pushed, therefore live; built, therefore installed.
- **Screenshot as proof of behaviour**, or one viewport as proof of
  responsive. Check the set: sizes, proportions, states, the whole list.
- **Accepting a proof package without checking it against the artifact**
  (duplicate images, sync numbers contradicting the measurement, gates
  counting entries instead of words).
- **"No news" from an empty read** — wrong code, wrong path, wrong
  account, top of the thread instead of the end. Confirm entity, account,
  and last item before declaring absence.
- **Hiding the remainder.** Announcing ready three times while items are
  still wrong (the Lia hand-sign iterations) teaches the owner to
  distrust the fourth announcement. Name what is missing in the same
  breath as what is done.
- **Defending instead of correcting.** Admit the error the moment it is
  found, fix it, re-verify the visible state, then announce again.

## Sources

Atlas 0.7.9 clone: `agent-pack/protocols/verification-and-evals.md`,
root `AGENTS.md` (evidence-before-claims law). Lucas's recorded history
(`MEMORY.md`, `memory/topics/github-projects.md`): v15/v16 verification,
Sala de Agentes read correction, ponte-galaxycut deploy correction,
Atlas evaluation status.
