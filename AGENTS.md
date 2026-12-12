# Haitian Dawah Curriculum

A Meccan-style dawah curriculum (Tawhid, the Unseen, the Hereafter) for Haitians shaped by Pentecostal and charismatic Christianity, delivered in Haitian Creole. A team of 13 agents writes it; the team is meant to run in Agent Hub (`~/projects/apps/agent-hub`). The roster and build order come from the owner's spreadsheet "Agent roster and build tracker" (made in Claude Cowork, 2026-12-11).

## Layout
- `agents/shared/mission.md`: the mission, audience and Master Plan every agent gets.
- `agents/shared/research-rules.md`: the rules for the four research agents.
- `agents/contracts.md`: Step 0, the shared records (Source Record, Excerpt, Insight, Glossary Entry) and the JSON envelope each agent's answer ends with.
- `agents/roles/<role>.md`: one file per agent: identity, input, workflow, output template, self-check.
- `agents/gemini/NN-<role>.prompt.md`: paste-ready prompts, built by `scripts/build-prompts.sh`. Don't edit these by hand; edit the parts and rebuild (`--check` reports stale ones).
- `research/inbox/`: research agents' records, one `.json` + `.md` per run, named `YYYY-MM-DD-<role>-<run>`. Written by Agent Hub after its checks.
- `research/glossary.json`: the team glossary (Lisan's proposals; the Creole Linguist approves).
- `research/dossiers/<round>.json` + `.md`: the Research Manager's dossier for each research round.
- `agents/roles/dawah-strategist.md`: the Dawah Strategist's role, including the Lesson format (it isn't in `contracts.md`, since only he and the Strategy module use it).
- `strategy/series.json`: the current teaching arc (lessons in order); every version is kept in `strategy/series/<date>-<run>.json` + `.md`.
- `agents/roles/scriptwriter.md`: the Scriptwriter's role and script format (scripture only as placeholders: `[QURAN 112:1-4]`, `[HADITH …]`, `[BIBLE …]`).
- `agents/roles/strategy-manager.md`: the Strategy Manager's planning rules and review format. A review sits beside its draft as `drafts/<lesson>/<draft>.review.json` and `.review.md`.
- `agents/roles/quranic-validator.md`: the Quranic Validator's role (English validation before the human scholar, and Kreyòl back-check after the Creole Linguist). Outputs sit beside the draft as `<draft>.validation.json/.md`, `<draft>.validated.json/.md`, `<draft>.scholar.json` (human scholar gate — never written by an agent), and `<draft>.backcheck.json/.md`.
- `agents/roles/creole-linguist.md`: the Haitian Creole Linguist's role (transcreates scholar-approved English scripts into Kreyòl and approves Lisan's glossary proposals). Outputs sit beside the draft as `<draft>.ht.json` and `.ht.md`.
- `agents/roles/peer-reviewer.md`: the Peer Reviewer's role (final Kreyòl review after the Quranic Validator's back-check). Outputs sit beside the draft as `<draft>.peer.json` and `.peer.md`, and approved lessons are written to `lessons/<lesson>-<title>.md` + `.json`.
- `agents/roles/validation-manager.md`: the Validation Manager's planning rules over the Linguistic & Validation module (Mutqin, Baligh, Adib), enforcing the human scholar gate.
- `agents/roles/director.md`: the Director's executive oversight across all three modules (Naqib, Mudabbir, Mushrif), keeping the curriculum aligned on the Meccan Master Plan.
- `drafts/<lesson>/<date>-<run>.md` + `.json`: the Scriptwriter's English drafts, one lesson per run, awaiting the Quranic Validator.

## Team
| # | Agent | Module | Reports to | Model |
|---|---|---|---|---|
| 1 | Scout | Research | Research Manager | Gemini |
| 2 | Ethnographer | Research | Research Manager | Gemini |
| 3 | Comparative Theologian | Research | Research Manager | Gemini |
| 4 | Lexicographer | Research | Research Manager | Gemini |
| 5 | Research Manager (Naqib) | Research | Director | Gemini |
| 6 | Dawah Strategist (Murshid) | Strategy | Strategy Manager | ChatGPT (Codex) |
| 7 | Scriptwriter (Khatib) | Strategy | Strategy Manager | ChatGPT (Codex) |
| 8 | Strategy Manager (Mudabbir) | Strategy | Director | ChatGPT (Codex) |
| 9 | Quranic Validator (Mutqin) | Linguistic & Validation | Validation Manager | Claude |
| 10 | Haitian Creole Linguist (Baligh) | Linguistic & Validation | Validation Manager | Claude |
| 11 | Peer Reviewer (Adib) | Linguistic & Validation | Validation Manager | Claude |
| 12 | Validation Manager (Mushrif) | Linguistic & Validation | Director | Gemini |
| 13 | Director (Qayyim) | Orchestration | (none) | Claude |

Owner's rule: research agents and Validation Manager on Gemini (Hydrogen/Neon), Strategy module on ChatGPT (Codex Terra/Luna), Linguistic & Validation specialists on Claude (Sonnet/Haiku); the Director is Claude Opus.

## Rules that hold for every agent (from the spreadsheet)
- The Comparative Theologian represents Christian beliefs fairly, in their strongest form.
- The Lexicographer's glossary is shared with the Scriptwriter and the Creole Linguist.
- The Quranic Validator never quotes from memory; it checks the English script and the Creole back-check.
- Review order: Validator → human scholar → Creole Linguist → Validator back-check → Peer Reviewer.

## Related folders
- Glossary seed: `~/projects/apps/Islamic Apps/islam-limye-ayiti/Vokabilè_Islamik_Ayisyen.xlsx`.
- Kreyòl speech-to-text: `~/projects/infrastructure/creole-stt`.
- Imam-reviewed Kreyòl renderings of the Qur'an: `~/projects/apps/Islamic Apps/quran-creole-translation-platform`.
