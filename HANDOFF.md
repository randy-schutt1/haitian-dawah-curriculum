# HANDOFF — Haitian Dawah Curriculum

## Where things stand (2026-12-11)
- **Decided by the owner:** the agents live in Agent Hub; the Director is Claude; research agents are Gemini, reviewer and linguist are Claude, the drafter is ChatGPT (Codex).
- **Built:**
  - Step 0, the data contracts (`agents/contracts.md`).
  - The shared mission and research rules.
  - Role files and paste-ready Gemini prompts for the Scout, Ethnographer, Comparative Theologian and Lexicographer.
- **Not built:**
  - The other nine agents.
  - The Agent Hub wiring: roster agents, a building for this folder in `lib/towns.ts`, routine kinds that run these prompts and import `research/inbox/`.
- **Not yet run:** none of the prompts has been run in Gemini. No research output exists yet.
- **Still undecided:**
  - Which model runs the Research, Strategy and Validation Managers and the Dawah Strategist.
  - Who the human scholar is, and how sign-off works.

## Next
1. The owner runs the Scout, then the other three research prompts, in Gemini (see README) and saves the answers in `research/inbox/`.
2. Read those answers: check the JSON parses, the IDs line up, and the excerpts look verbatim. Tighten the prompts where Gemini drifted.
3. The Research Manager (role file, prompt and import of `research/inbox/`), then the Strategy module, in spreadsheet order.
4. Agent Hub wiring, on a branch in `apps/agent-hub`. Suggest an Arabic name plus one alternative for each agent first (the owner's pattern).

## External blockers
- **Gemini can't run from Agent Hub.** Gemini CLI refuses the owner's Google sign-in (IneligibleTierError), and `apps/agent-hub/.env.local` has no `GEMINI_API_KEY`. Until there is a key, the owner runs the research prompts by hand in the Gemini app. To enable:
  1. Create a key at https://aistudio.google.com/apikey.
  2. Add `GEMINI_API_KEY=...` to `apps/agent-hub/.env.local`.
  3. Restart Agent Hub.

  Verify: summon a Gemini agent in any building; the toast shows its reply instead of a sign-in error.
