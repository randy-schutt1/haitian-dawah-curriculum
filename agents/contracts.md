# Shared data contracts (Step 0)

Every agent reads and writes these four records: **Source Record, Excerpt, Insight, Glossary Entry**. In the skeletons below, `"a | b | c"` means "use exactly one of these words", and a description in a string means "fill this in". Use `null` when you don't know; never guess to fill a field.

## The envelope
Your final JSON block is one object. Leave out the arrays you don't produce.

```json
{
  "agent": "scout | ethnographer | comparative-theologian | lexicographer",
  "brief": "the brief you worked from, in one line",
  "date": "YYYY-MM-DD",
  "sources": [],
  "excerpts": [],
  "insights": [],
  "glossary": []
}
```

**IDs.** Number your own records within this answer: sources `S1, S2…`, excerpts `E1…`, insights `I1…`, glossary entries `G1…`. When you add records to a set you were given, start at your own range so nothing clashes: Ethnographer from 101 (`E101`, `I101`), Comparative Theologian from 201, Lexicographer from 301. Refer to records you were given by their IDs exactly as given. Agent Hub assigns permanent IDs on import.

## Source Record (written by the Scout)
```json
{
  "id": "S1",
  "kind": "video | audio | livestream | broadcast | article | book | social-post",
  "title": "title as published",
  "speaker": "name as shown publicly, or null",
  "ministry": "church or ministry, or null",
  "tradition": "pentecostal | charismatic | baptist | adventist | other-protestant | catholic-charismatic | catholic | vodou | other | unknown",
  "place": "city and country of the church or broadcast, or null",
  "audience": "haiti | diaspora | both | unknown",
  "languages": ["ht", "fr", "en"],
  "published": "YYYY-MM-DD, or YYYY, or null",
  "url": "direct link you opened",
  "platform": "youtube | facebook | tiktok | instagram | radio | website | other",
  "duration_min": 0,
  "transcript": "captions | auto-captions | machine-transcript | text | none",
  "reviewed": "full | partial | not-reviewed",
  "topics": ["from the topic list"],
  "why": "one line: why this source matters for the brief",
  "notes": "anything that limits its reliability, or null"
}
```

## Excerpt (written by the Scout; also by any agent that quotes a source)
```json
{
  "id": "E1",
  "source": "S1",
  "where": "mm:ss-mm:ss, or page/paragraph",
  "lang": "ht | fr | en",
  "text": "verbatim, in the original language",
  "gloss_en": "faithful English rendering",
  "topics": ["from the topic list"],
  "scripture_cited": ["as the speaker cited it, e.g. \"Jan 14:6\""],
  "heard_as": "read | heard | captions | auto-captions | machine-transcript",
  "confidence": "high | medium | low"
}
```

## Insight (written by the Ethnographer and the Comparative Theologian)
```json
{
  "id": "I101",
  "by": "ethnographer | comparative-theologian",
  "type": "from the insight types below",
  "claim": "one or two sentences",
  "evidence": ["E1", "E4", "S2"],
  "external": ["sources outside the given set: title + URL, or a Bible/Qur'an reference"],
  "spread": "one-source | several | pervasive",
  "confidence": "high | medium | low",
  "for_teaching": "one line: what this could mean for a Meccan-style lesson",
  "caution": "one line, or null"
}
```

Insight types:
- Ethnographer: `felt-need`, `belief`, `rhetorical-pattern`, `bridge-point`, `friction-point`, `sensitivity-flag`.
- Comparative Theologian: `shared-ground`, `divergence`, `strongest-case`, `tension-in-text`, `weak-argument`, `quran-theme`.

## Glossary Entry (written by the Lexicographer)
```json
{
  "id": "G301",
  "term": "the Kreyòl word in standard spelling",
  "variants": ["other spellings or forms heard"],
  "fr": "French equivalent, or null",
  "en": "English meaning",
  "register": "christian | vodou | islamic | general",
  "sense": "what it means to this audience, including its connotations",
  "evidence": ["E2"],
  "dawah_use": "use | use-with-care | avoid",
  "instead": "the preferred term when use-with-care or avoid, else null",
  "islamic_term": "the Islamic concept it touches (Arabic and English), or null",
  "seed_match": "the matching entry in Vokabilè Islamik Ayisyen, or \"new\"",
  "status": "proposed",
  "notes": "or null"
}
```
`status` is always `proposed` from you; the Haitian Creole Linguist approves entries.

`machine-transcript` means the words came from a speech-recognition model (Agent Hub transcribes Kreyòl audio that has no real captions). Treat its wording as approximate: names, Bible references and some words may be wrong.

## Topic list (for sources and excerpts)
god-nature, trinity, jesus-divinity, holy-spirit, prophets, scripture, salvation, blood-of-jesus, spiritual-warfare, deliverance, demons-jinn, angels, vodou-lwa, curses-protection, healing-miracles, prophecy-tongues, prayer-fasting, death-afterlife, heaven-paradise, hell, judgment, resurrection, islam-muslims, identity-culture, suffering-hope, prosperity, morality, other
