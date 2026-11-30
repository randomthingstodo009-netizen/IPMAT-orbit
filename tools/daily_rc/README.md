# Daily RC bank

Original exam-level passages for the Daily VARC course, one per day.

`passages.json` is a list; each entry is

    {
      "id": "rc01",
      "topic": "Ecology",
      "title": "The baseline problem",
      "passage": ["paragraph", "paragraph", ...],
      "questions": [
        {"type": "main-idea" | "inference" | "tone" | "detail" | "application" | "assumption",
         "q": "...", "options": ["...", "...", "...", "..."],
         "answer": 2, "why": "..."}
      ]
    }

Every question has exactly four options and a written explanation. The prose is
authored for this project; nothing is copied from a published paper. Question
types follow what IIM Indore actually sets: central argument, inference,
author's attitude, application to a new case, and detail-in-passage.

`tools/build_daily_varc.py` attaches passage `n` to course day `n`, so the
course order is the order of this file.
