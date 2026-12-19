# Contributing — a living guide

This guide grows from real projects. A rule enters only after it was earned:
something broke, a user noticed, a launch taught a lesson. Theory without a
scar does not get in.

## How Lucas adds something new

1. **Name the lesson in one sentence.** "The language selector must never
   cover the logo." If it cannot be said in one sentence, it is not ready.
2. **Pick the topic** (or propose a new one). Topics are files, one per
   theme, in both doors.
3. **Write both doors:**
   - `human/<topic>.md` — teach a person: why it matters, how to do it,
     the real example where it was learned, common mistakes.
   - `ai/<topic>.md` — instruct an agent: executable rules, a checklist,
     and the proof criterion (what visible state proves it is done).
4. **Add the example.** Every rule cites the project where it was learned.
   No example, no rule.
5. **Update the indexes:** README table, `llms.txt`, `ai/AGENTS.md` list.
6. **Changelog entry** under Unreleased, then date it on release.

## Style rules for the guide itself

- English first; README.pt-BR.md is the Portuguese door.
- Writing follows [human/writing-anti-generic.md](human/writing-anti-generic.md):
  name the obvious default, escape through project specifics.
- Credit sources. Adapted material keeps its license and attribution
  (for example, the anti-algorithm method credits mankidev, MIT).
- Proportional honesty: never claim the guide proves more than it does.

## For outside contributors

Open an issue with the lesson, the project where you learned it, and which
topic it belongs to. Pull requests that add both doors plus an example are
the fastest to merge.
