#!/usr/bin/env python3
"""Writes the LSAT bank as one course file for its public site: python3 lsat-site/course.py > course.json

The format is study/course/v1 (https://github.com/bamr87/study/blob/main/docs/course-format.md).
The bank in backend/law_ai/lsat/services/data/ stays the only place where the content is written.
This reads the files as they are: no Django, no database, only the standard library.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "backend" / "law_ai" / "lsat" / "services" / "data"
GITHUB = "https://github.com/bamr87/law-ai"
CHECKED = "2026-12-27"  # when somebody last compared the format below with LSAC's pages

LEVEL = {"intro": "easy", "easy": "easy", "med": "medium", "hard": "hard", "elite": "hard"}
#: Articles of these kinds are about the whole test, whatever sections they name.
GENERAL = {"orientation", "strategy", "review-method"}

START = """
1. **Read** [[lesson:lsat-exam-architecture]] and [[lesson:building-a-study-plan]]. They take ten minutes.
2. **Learn one question type at a time.** The [[topic:LR|guide]] has a page for each: how to recognise it, how to work it, and the wrong answers it is built around.
3. **Practise it.** Every question explains why the right answer is right and the others are not. What you miss comes back in the review, first after a day, then later and later.
4. **Take a timed section,** and then a whole practice test, once the types are familiar.

This site works without a server. Three things of the [full Law AI lab](https://github.com/bamr87/law-ai) need one, and are not here: a tutor to talk a question through, a second opinion that solves a question on its own, and statistics that follow you to another device.
"""

NOTICE = f"""
All questions, passages and articles were written for this site. None is from a real LSAT. LSAT is a registered trademark of the Law School Admission Council (LSAC), which neither made nor endorses this course. It is [open source]({GITHUB}) under the MIT licence, and its content is in the public domain (CC0). Nothing here is legal advice.
"""

MIX = "The questions are original, and not calibrated against a real LSAT, so your share of right answers does not translate into a score from 120 to 180."


def load(name: str) -> list[dict[str, Any]]:
    content = json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))
    return content["items"]


# --- text -------------------------------------------------------------------------------------

EMPHASIS = re.compile(r"(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])")


def plain(text: str) -> str:
    """The bank's plain text as Markdown. It uses no markup but `*emphasis*`."""
    parts: list[str] = []
    end = 0
    for match in EMPHASIS.finditer(text):
        parts += [escape(text[end : match.start()]), f"*{escape(match[1])}*"]
        end = match.end()
    return "".join(parts) + escape(text[end:])


def escape(text: str) -> str:
    text = re.sub(r"([\\*_`\[\]<~|])", r"\\\1", text)
    return re.sub(r"^(\s*)(#|>|[-+] |\d+[.)] )", r"\1\\\2", text, flags=re.M)


def bullets(items: list[str], *, ordered: bool = False) -> str:
    return "\n".join(f"{f'{i}.' if ordered else '-'} {item}" for i, item in enumerate(items, 1))


def table(head: list[str], rows: list[list[str]]) -> str:
    line = lambda cells: "| " + " | ".join(c.replace("\n", " ") or " " for c in cells) + " |"  # noqa: E731
    return "\n".join([line(head), "|" + " --- |" * len(head), *map(line, rows)])


# --- the letters of the choices ---------------------------------------------------------------
#
# The site shuffles the choices, so a letter in an explanation has to move with its choice:
# "B follows" becomes "[[option:2]] follows". A capital A is a letter only before a verb.

LETTER = re.compile(r"(?<![A-Za-z0-9.'’&])([A-E])(?![A-Za-z0-9&]|\.[A-Z])")
VERB = re.compile(r"\s+(?:\w*[^s\W]s|and|or|must|would|could|may|only|merely|never|directly|also|alone|cannot|the|as|in|to|of|by)(?![\w-])")


def letters(text: str) -> str:
    def replace(match: re.Match[str]) -> str:
        rest = text[match.end() :]
        article = match[1] == "A" and re.match(r"\s+[a-z'‘]", rest) and not VERB.match(rest)
        return match[0] if article else f"[[option:{ord(match[1]) - 64}]]"

    # The text is escaped before, so an escaped bracket cannot be mistaken for one of these.
    return LETTER.sub(replace, text)


def fixed(question: dict[str, Any], passage: dict[str, Any] | None, guide: dict[str, Any] | None) -> bool:
    """Whether A to E can also be something else here: a passage, a person in a game, a statement."""
    if passage and passage.get("passage_b"):
        return True
    diagrams = [step["representation"] for step in (guide or {}).get("steps", []) if step.get("representation")]
    if any(LETTER.search(rule["symbols"]) for rep in diagrams for rule in rep.get("rules", [])):
        return True
    said = " ".join([question["stem"], *(c["text"] for c in question["choices"])])
    return bool(re.search(r"(?<![A-Za-z0-9.])[B-E](?![A-Za-z0-9.'’])", said))


# --- diagrams of the solving guides -----------------------------------------------------------

MARK = {"yes": "✓", "no": "✗", "maybe": "?"}


def diagram(rep: dict[str, Any], letter: Any) -> str:
    kind = rep["rep_type"]
    note = f"\n\n{letter(plain(rep['note']))}" if rep.get("note") else ""
    if kind == "notation":
        rows = [[plain(r["rule_text"]), plain(r["symbols"]), letter(plain(r.get("note") or ""))] for r in rep["rules"]]
        return table(["Rule", "In symbols", "Note"], rows) + note
    if kind == "sequence":
        rows = [["Placed", *(plain(rep["placements"].get(slot, "")) for slot in rep["slots"])]]
        if rep.get("exclusions"):
            rows.append(["Not here", *(", ".join(rep["exclusions"].get(slot, [])) for slot in rep["slots"])])
        return f"To place: {', '.join(rep['entities'])}\n\n" + table(["Slot", *rep["slots"]], rows) + note
    if kind == "grid":
        cells = {(c["row"], c["column"]): c for c in rep["cells"]}
        rows = []
        for row in rep["rows"]:
            line = [letter(row)]
            for column in rep["columns"]:
                cell = cells.get((row, column))
                line.append("" if not cell else MARK.get(cell["mark"], plain(cell["mark"])) + (f" {plain(cell['note'])}" if cell.get("note") else ""))
            rows.append(line)
        return table(["Choice", *map(plain, rep["columns"])], rows) + note
    if kind == "argument_map":
        names = {n["id"]: n for n in rep["nodes"]}
        arrows = {e["from"]: f"{e['relation']} the {names[e['to']]['role']}" for e in rep["edges"]}
        return bullets([f"**{n['role'].capitalize()}**{f' ({arrows[i]})' if i in arrows else ''}: {plain(n['text'])}" for i, n in names.items()]) + note
    if kind == "passage_map":
        return table(["Paragraph", "Its role", "What it says"], [[str(p["paragraph"]), plain(p["role"]), plain(p["gist"])] for p in rep["paragraphs"]]) + note
    sys.exit(f"guides.json: no way to show a diagram of the type {kind}")


# --- parts of the course ----------------------------------------------------------------------


def front_matter(file: Path) -> tuple[dict[str, Any], str]:
    head, body = file.read_text(encoding="utf-8")[4:].split("\n---\n", 1)
    fields: dict[str, Any] = {}
    for line in head.split("\n"):
        key, colon, value = line.partition(":")
        value = value.strip()
        if colon and not key.startswith((" ", "-")):
            fields[key] = [v.strip().strip("\"'") for v in value[1:-1].split(",") if v.strip()] if value.startswith("[") else value.strip("\"'")
        elif line.strip():
            fields["references"] = fields["references"] or []
            field = re.match(r"\s*(-)?\s*(title|url|note): (.+)$", line)
            if not field:
                sys.exit(f"{file.name}: cannot read the line {line!r}")
            if field[1]:
                fields["references"].append({})
            fields["references"][-1][field[2]] = field[3].strip().strip("\"'")
    return fields, body.strip()


def references(items: list[dict[str, Any]] | None) -> dict[str, Any]:
    kept = [{k: v for k, v in item.items() if v} for item in items or []]
    return {"references": kept} if kept else {}


def section_text(section: dict[str, Any]) -> str:
    return "\n\n".join([
        plain(section["description"]),
        bullets([f"**{name}:** {plain(section[key])}" for name, key in (("Format", "format"), ("Time", "timing"), ("Score", "scoring"))]),
        "**What it asks of you**\n\n" + bullets([plain(s) for s in section["skills"]]),
        "**What helps**\n\n" + bullets([plain(t) for t in section["tips"]]),
    ])


def articles(topics: set[str], objectives: set[str]) -> list[dict[str, Any]]:
    # The reading lists put the articles in a good order, so the guide follows them.
    order = list(dict.fromkeys(i for track in load("library_tracks") for i in track["article_ids"]))
    out = []
    for file in sorted((DATA / "library").glob("*.md"), key=lambda f: (order.index(f.stem) if f.stem in order else len(order), f.stem)):
        fields, body = front_matter(file)
        if fields["status"] != "reviewed":
            continue
        sections = [s for s in fields["sections"] if s in topics]
        general = fields["kind"] in GENERAL or not sections or len(sections) > 2
        related = [f"[[lesson:{i}]]" for i in fields.get("related", [])]
        body = re.sub(r"\[\[article:", "[[lesson:", body)
        if related:
            body += "\n\n## Read next\n\n" + bullets(related)
        out.append({
            "id": fields["id"], "topic": "start" if general else sections[0], "title": fields["title"], "summary": fields["summary"],
            "objectives": [a for a in fields.get("archetypes", []) if a in objectives], "concepts": fields.get("concepts", []), "body": body, **references(fields.get("references") or []),
        })
    return out


def playbooks() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """One objective for each kind of question, and a lesson that says how to work it."""
    content = json.loads((DATA / "playbooks.json").read_text(encoding="utf-8"))
    strategies = {s["id"]: s for s in content["strategies"]}
    traps = {t["id"]: t for t in content["traps"]}
    title_of = titles()
    objectives, lessons = [], []
    for book in content["playbooks"]:
        name, topic = book["archetype_id"], book["archetype_id"].split("-")[0].upper()
        title = title_of[name]
        method = bullets([plain(step) for step in book["method"]], ordered=True)
        objective = {"id": name, "topic": topic, "title": title, "method": f"{plain(book['task'])}\n\n{method}"}
        if topic == "LG":
            objective["weight"] = 0
        objectives.append(objective)
        parts = [
            "## How to recognise it\n\n" + bullets([f"*{plain(cue)}*" for cue in book["cues"]]),
            f"## What it asks\n\n{plain(book['task'])}",
            f"## How to work it\n\n{method}",
        ]
        if book.get("strategy_ids"):
            parts.append("## Strategies that fit\n\n" + bullets([f"**{plain(strategies[s]['name'])}.** {plain(strategies[s]['summary'])}" for s in book["strategy_ids"]]))
        if book.get("trap_ids"):
            parts.append("## Wrong answers to expect\n\n" + bullets([f"**{plain(traps[t]['name'])}.** {plain(traps[t]['summary'])}" for t in book["trap_ids"]]))
        if close := book.get("confused_with"):
            parts.append("## Easy to confuse with\n\n" + bullets([f"[[lesson:how-{i}|{title_of[i]}]]" for i in close]))
        lessons.append({"id": f"how-{name}", "topic": topic, "title": f"How to: {title}", "summary": plain(book["task"]), "objectives": [name], "body": "\n\n".join(parts)})
    return objectives, lessons


def titles() -> dict[str, str]:
    """The names of the kinds of questions. They are in the taxonomy, not in the playbooks."""
    source = (REPO / "backend/law_ai/lsat/factory/taxonomy.py").read_text(encoding="utf-8")
    return dict(re.findall(r'id="([a-z]{2}-[a-z0-9-]+)",\s*section="\w\w",\s*name="([^"]+)"', source))


def questions(passages: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    guides = {g["question_id"]: g for g in load("guides")}
    out = []
    for section in ("lr", "rc", "lg"):
        for q in sorted(load(f"{section}_bank"), key=lambda q: q["id"]):
            keep = fixed(q, passages.get(q.get("passage_id") or ""), guides.get(q["id"]))
            letter = (lambda text: text) if keep else letters
            right = ord(q["correct"]) - 65
            item: dict[str, Any] = {
                "id": q["id"], "objective": q["archetype"], "level": LEVEL[q["difficulty"]], "ask": plain(q["stem"]),
                "options": [{"text": plain(c["text"]), **({"right": True} if i == right else {})} for i, c in enumerate(q["choices"])],
                "why": letter(plain(q["explanation"])), "concepts": q.get("concepts", []), **references(q.get("references")),
            }
            if keep:
                item["keep"] = True
            if q.get("passage_id"):
                item["passage"] = q["passage_id"]
            notes = [letter(plain(q["contrast_note"]))] if q.get("contrast_note") else []
            if (q.get("review") or {}).get("method") == "machine-judge":
                notes.append("This question was checked by a machine, and not yet edited by a person.")
            if notes:
                item["note"] = "\n\n".join(notes)
            if q["id"] in guides:
                item["steps"] = []
                for step in guides[q["id"]]["steps"]:
                    text = letter(plain(step["text"]))
                    if step.get("representation"):
                        text += "\n\n" + diagram(step["representation"], letter)
                    item["steps"].append({"title": step["title"], "text": text, **({"spoiler": True} if step.get("spoiler") else {})})
            out.append(item)
    return out


def passage(p: dict[str, Any]) -> dict[str, Any]:
    if p.get("setup"):
        rules = [re.sub(r"^\d+[.)]\s*", "", rule) for rule in p["rules"]]
        body = plain(p["setup"]) + "\n\n" + bullets([plain(rule) for rule in rules], ordered=True)
    elif p.get("passage_b"):
        body = f"### {p.get('title_a') or 'Passage A'}\n\n{plain(p['passage'])}\n\n### {p.get('title_b') or 'Passage B'}\n\n{plain(p['passage_b'])}"
    else:
        body = plain(p["passage"])
    return {"id": p["id"], "title": p["title"], "body": body}


def essay(prompt: dict[str, Any], rubric: dict[str, Any]) -> dict[str, Any]:
    names = {c["id"]: c["name"] for c in rubric["criteria"]}
    model = prompt["model_response"]
    task = [
        f"**{plain(prompt['issue'])}**", plain(prompt["context"]),
        "**The positions**\n\n" + bullets([f"**{plain(p['name'])}.** {plain(p['summary'])}" for p in prompt["positions"]]),
        "**Perspectives to work with**\n\n" + bullets([plain(p["text"]) for p in prompt["perspectives"]]),
        plain(prompt["task"]),
        f"The real test gives you {prompt.get('prewriting_minutes', 15)} minutes to read and plan, and then {prompt.get('time_limit_minutes', 35)} minutes to write.",
    ]
    return {
        "id": prompt["id"], "topic": "WS", "title": prompt["title"], "task": "\n\n".join(task), "minutes": prompt.get("prewriting_minutes", 15) + prompt.get("time_limit_minutes", 35),
        "rubric": [{"title": c["name"], "levels": [{"points": int(level), "text": note} for level, note in sorted(c["band_notes"].items())]} for c in rubric["criteria"]],
        "model": f"{plain(model['essay'])}\n\n**What it does well**\n\n" + bullets([f"**{names[a['criterion_id']]}.** {plain(a['note'])}" for a in model["annotations"]]),
    }


def exams() -> list[dict[str, Any]]:
    lr = {"title": "Logical Reasoning", "minutes": 35, "pick": [{"topic": "LR", "count": 25}]}
    rc = {"title": "Reading Comprehension", "minutes": 35, "pick": [{"topic": "RC", "count": 24}]}
    return [
        {
            "id": "today", "title": "The LSAT until June 2027",
            "about": f"The three scored sections, with the real times and the ten-minute break. The real test has a fourth section of 35 minutes, which is not scored and not marked as such. Its Reading Comprehension has 27 questions; here it is 24, as each passage has six. {MIX}",
            "sections": [lr, {**rc, "break": 10}, lr],
        },
        {
            "id": "august-2027", "title": "The LSAT from August 2027",
            "about": f"From August 2027, the test has three sections: Reading Comprehension with six passages in 52 minutes, and two of Logical Reasoning with 32 questions in 45 minutes, with a break of ten minutes after each of the first two. Some questions in every section are not scored. The real Reading Comprehension has 40 questions; here it is 36. {MIX}",
            "sections": [
                {**rc, "minutes": 52, "pick": [{"topic": "RC", "count": 36}], "break": 10},
                {**lr, "minutes": 45, "pick": [{"topic": "LR", "count": 32}], "break": 10},
                {**lr, "minutes": 45, "pick": [{"topic": "LR", "count": 32}]},
            ],
        },
        {"id": "one-lr", "title": "One section of Logical Reasoning", "about": "25 questions in 35 minutes: about 1 minute and 25 seconds for each.", "sections": [lr]},
        {"id": "one-rc", "title": "One section of Reading Comprehension", "about": "Four passages with six questions each, in 35 minutes.", "sections": [rc]},
    ]


def course() -> dict[str, Any]:
    sections = {s["code"]: s for s in load("sections")}
    passages = {p["id"]: p for p in load("passages")}
    objectives, hows = playbooks()
    known = {o["id"] for o in objectives}
    # An essay is judged with a rubric and not by questions, so writing has one objective of its own.
    objectives.append({"id": "writing", "topic": "WS", "title": "Argue for a position"})
    texts = articles(set(sections), known)
    for text in texts:
        if text["topic"] == "WS":
            text["objectives"] = ["writing"]
    rubrics = {r["id"]: r for r in load("writing_rubrics")}
    order = {"start": 0, "LR": 1, "RC": 2, "WS": 3, "LG": 4}
    topics = [{"id": "start", "code": "Start", "title": "The test and your plan", "summary": "What the test is, how it is scored, and how to prepare for it."}]
    for code in ("LR", "RC", "WS", "LG"):
        section = sections[code]
        topics.append({"id": code, "title": section["name"], "about": section_text(section), "links": [{k: v for k, v in r.items() if v} for r in section["references"]]})
    lessons = sorted(texts + hows, key=lambda text: order[text["topic"]])
    return {
        "schema": "study/course/v1", "id": "lsat", "title": "LSAT",
        "summary": "Prepare for the LSAT: every type of question explained, original questions with full explanations, timed sections, and argumentative writing.",
        "edition": "The LSAT of 2026 and 2027, with the new format from August 2027",
        "checked": CHECKED, "skin": "plum", "legacy": "lsat-static",
        "start": START.strip(), "notice": NOTICE.strip(), "source": f"{GITHUB}/tree/main/lsat-site", "feedback": f"{GITHUB}/issues/new",
        "links": [
            {"title": "LSAC: types of LSAT questions", "url": "https://www.lsac.org/lsat/prep/types-lsat-questions", "note": "with official examples"},
            {"title": "LSAC: what changes in August 2027", "url": "https://www.lsac.org/lsat-will-look-little-different-starting-august-2027"},
        ],
        "topics": topics, "objectives": objectives, "lessons": lessons,
        "questions": questions(passages),
        "passages": [passage(p) for p in passages.values()],
        "concepts": [
            {
                "id": c["id"], "title": c["name"], "summary": plain(c["summary"]), "topics": c["sections"], "related": c["see_also"], **references(c["references"]),
                "body": "\n\n".join(filter(None, [plain(c["detail"] or ""), bullets([plain(e) for e in c["examples"]])])),
            }
            for c in load("concepts")
        ],
        "tracks": [{"id": t["id"], "title": t["name"], "summary": t["summary"], "lessons": t["article_ids"]} for t in load("library_tracks")],
        "exams": exams(),
        "essays": [essay(p, rubrics[p["rubric_id"]]) for p in load("writing_prompts")],
    }


if __name__ == "__main__":
    json.dump(course(), sys.stdout, ensure_ascii=False, indent=1)
    print()
