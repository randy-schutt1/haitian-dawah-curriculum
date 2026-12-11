# Haitian Dawah Curriculum

Running the research agents by hand in Gemini, until Agent Hub can run Gemini itself.

1. **Scout:** open a new Gemini chat, paste all of `agents/gemini/01-scout.prompt.md`, and send. To change what it looks for, edit the "Your brief for this run" section at the end before sending. Save Gemini's whole answer as `research/inbox/YYYY-MM-DD-scout.md`.
2. **Ethnographer, Comparative Theologian, Lexicographer:** each one gets a new chat. Paste its prompt file (`02-…`, `03-…`, `04-…`), then paste the Scout's JSON block (the last block of the Scout's answer) after the last line. For the Lexicographer, also attach `Vokabilè_Islamik_Ayisyen.xlsx` from `~/projects/apps/Islamic Apps/islam-limye-ayiti/`. Save each answer as `research/inbox/YYYY-MM-DD-<role>.md`.
3. The Research Manager (in Agent Hub) picks up from `research/inbox/`.

Use one chat per agent and per run, so the roles don't blur.
