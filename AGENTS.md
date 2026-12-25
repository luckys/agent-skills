# Repository Instructions

- Write repository prose, headings, comments, and example messages in English. Render source quotations and chapter titles in English; preserve source URLs, technical identifiers, proper names, attribution, and license notices.
- Follow the [skill layout and catalog](README.md#skill-structure). Give each `SKILL.md` a `name` and a `description` starting with “Use when” and naming concrete tasks. Keep decisions and workflow in the body; link to focused references for details and to related skills for guidance they already own.
- Put enforceable requirements in code or checks where practical. Before retiring a skill or an instruction that may affect outcomes, follow the [skill evaluation protocol](docs/skill-evaluation.md).
- Run `python3 -B -m unittest discover -s tests` for Boost behavior. Check skill metadata and reference paths after edits, and report agent evaluation separately from structural checks.
