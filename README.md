# Haitian Dawah Curriculum

## The Scout runs in Agent Hub
**Rahhal**, the Scout, works in the **Haitian Dawah** building (Taqwa Town) in Agent Hub (http://localhost:3039).
- **To run him:** Roster Book (R) → Rahhal → Haitian Dawah → **Run now**.
- **To change what he looks for:** edit his run brief at `~/.agent-hub/routines/rahhal-scout/brief.md`.

One job is two Gemini runs, with Agent Hub's own checks in between:
1. Gemini searches the web for sermons.
2. Agent Hub opens every link and reads title, channel, date, length and captions. It transcribes Kreyòl audio with the Kreyòl speech model, in the background, one recording at a time.
3. Gemini picks the excerpts from the transcripts.
4. Agent Hub keeps only quotes that are really in the transcript.

The result lands in `research/inbox/YYYY-MM-DD-scout-<run>.json` (the records) and `.md` (the report).

## The other three research agents, by hand in Gemini (for now)
Ethnographer, Comparative Theologian and Lexicographer each get a new Gemini chat:
1. Paste the agent's prompt file (`agents/gemini/02-…`, `03-…`, `04-…`).
2. Paste the Scout's JSON after the last line. That's the contents of the latest `research/inbox/*-scout-*.json`.
3. For the Lexicographer, also attach `Vokabilè_Islamik_Ayisyen.xlsx` from `~/projects/apps/Islamic Apps/islam-limye-ayiti/`.
4. Save each answer as `research/inbox/YYYY-MM-DD-<role>.md`.

Use one chat per agent and per run, so the roles don't blur. `agents/gemini/01-scout.prompt.md` still works by hand too, but it can't check its quotes the way Agent Hub does.
