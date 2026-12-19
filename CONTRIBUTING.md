# Contributing — a living guide

This guide grows by method, not by opinion. A rule enters only when it can
be supported by a concrete case: an observable failure, a measured result,
or a worked example that shows the rule in operation.

## How to add something new

1. **Name the rule in one sentence.** "The language selector must never
   cover the logo." If it cannot be said in one sentence, it is not ready.
2. **Pick the topic** (or propose a new one). Topics are files, one per
   theme, in both doors.
3. **Write both doors:**
   - `human/<topic>.md` — teach a person: why it matters, how to do it,
     a worked example, common mistakes.
   - `ai/<topic>.md` — instruct an agent: executable rules, a checklist,
     and the proof criterion (what visible state proves it is done).
4. **Add the example.** Every rule includes a concrete example — a generic
   scenario is enough; no personal or project history is required.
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

Open an issue with the proposed rule, a concrete example that supports it,
and which topic it belongs to. Pull requests that add both doors plus an example are
the fastest to merge.
