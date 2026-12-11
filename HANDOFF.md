# HANDOFF — Haitian Dawah Curriculum

## Where things stand (2026-12-11)
- **Decided by the owner:** the agents live in Agent Hub; the Director is Claude; research agents are Gemini, reviewer and linguist are Claude, the drafter is ChatGPT (Codex).
- **Built:**
  - Step 0, the data contracts (`agents/contracts.md`; `machine-transcript` added for Kreyòl audio the speech model transcribes).
  - The mission and research rules.
  - Role files and paste-ready Gemini prompts for the four research agents.
- **Scout live in Agent Hub (v0.11.1):** Rahhal, routine `rahhal-scout`, in the Haitian Dawah building.
  - Gemini (through Antigravity, your sign-in) searches; Agent Hub opens the links, reads captions and transcribes Kreyòl audio; Gemini picks excerpts; code keeps only quotes found in the transcript.
  - Output: `research/inbox/<date>-scout-<run>.json` + `.md`. See README.
  - First job (search run `789db959`): 17 sermons opened, 6 Kreyòl sermons being transcribed at handoff. Its records were not in `research/inbox/` yet.
- **Not built:**
  - The other 12 agents in Agent Hub. Ethnographer, Theologian and Lexicographer run by hand in Gemini for now.
  - The Research Manager, which reads `research/inbox/`.
- **Still undecided:**
  - Models for the three managers and the Dawah Strategist.
  - Who the human scholar is, and how sign-off works.

## Next
1. Check the first Scout job's records in `research/inbox/` (quotes vs transcripts, how noisy the machine transcripts are), then run the other three research prompts on them (see README).
2. Read those answers: check the JSON parses, the IDs line up, and the excerpts look verbatim. Tighten the prompts where Gemini drifted.
3. The Research Manager (role file, prompt and import of `research/inbox/`), then the Strategy module, in spreadsheet order.
4. Agent Hub wiring, on a branch in `apps/agent-hub`. Suggest an Arabic name plus one alternative for each agent first (the owner's pattern).

## External blockers
- **Gemini CLI can't run from Agent Hub** (no `GEMINI_API_KEY`). The Scout doesn't need it: it runs Gemini through Antigravity's CLI on the owner's sign-in. Agents that read files (the other research agents, if moved into Agent Hub) would need either the key or the same inline-prompt approach. To add the key:
  1. Create a key at https://aistudio.google.com/apikey.
  2. Add `GEMINI_API_KEY=...` to `apps/agent-hub/.env.local`.
  3. Restart Agent Hub.

  Verify: summon a Gemini agent in any building; the toast shows its reply instead of a sign-in error.
