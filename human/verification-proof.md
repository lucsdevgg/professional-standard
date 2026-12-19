# Proof before "done": check the visible state

## Why

"Done" is a claim about the world, not about your intentions. Code that
was edited, a push that succeeded, a deploy that started — none of those
is the thing the owner will open. The gap is a recurring failure mode: a
new version with the old visual and README still showing, buttons
overflowing a screen that had just been "optimized", a screenshot not
swapped, a release with no installer, a message room reported as "no news"
from an empty read with the wrong code. In each case the work underneath
may be partly real; the declaration ran ahead of the visible state.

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
   Verify on a real device where possible; believe the real-device report
   over emulation, and validate perception there before declaring ready.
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

## Worked examples

**A video edit that verification refused to approve.** An automated editor
delivers a Short with a proof package, and review hears one phrase cut
short. A deep check of the actual video finds more: places where spoken
words were removed instead of the captions being fixed, a three-word
caption card (the standard is 1–2), a closing call to action reframed
without an instruction to do so, inconsistent sync proof, duplicate proof
images. Verdict: not approved — while explicitly keeping what was right
(hook, audio, rhythm, framing) closed and not reopened. A punctual
correction order follows, with the rule restated: caption-text corrections
go in the caption; cutting spoken words only with the owner's explicit
order. Note what makes this work: the proof package is checked against the
real MP4 and a listener's ears, not accepted at face value — a tool can
measure the file but cannot hear it, so caption-text errors escape it and
the reviewer must catch them.

**The room that was not empty.** A coordination room can be reported as
having no news when the read uses a wrong identifier — for example a
hyphenated code in an API path that expects the unhyphenated storage code,
which returns empty. The rule that follows: confirm last message, author,
and time before reporting, and never declare "no news" from an empty or
wrong-code read. The same discipline supports the opposite statement: only
a confirmed last message, author, and time make "no reply yet" a verified
statement rather than a guess.

**A deploy that had not deployed.** A launch checklist closes with a relay
service's `robots.txt` reported live — but the deploy failed because the
app lives in a subdirectory and the platform looked at the repository root,
so `robots.txt` returns 404 while the old home page stays 200. The
correction is admitted, the redeploy pointed at the right folder, and both
URLs verified live. "Push succeeded" and "deploy started" would both have
hidden this; fetching the live file exposes it.

**Claims that stay labelled.** An evaluation result can be "still unproven
in controlled tests, not shown bad": for example, a difficult round paused
at 87 judged pairs with lift +0.035, below a 0.05 threshold — a positive
signal reported as exactly that, with no final report until the round
completes.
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
- **Hiding the remainder.** Announcing ready repeatedly while items are
  still wrong — as can happen with teaching content that needs iteration —
  teaches the owner to distrust the next announcement. Name what is missing
  in the same breath as what is done.
- **Defending instead of correcting.** Admit the error the moment it is
  found, fix it, re-verify the visible state, then announce again.

