"""The LSAT study site (lsat-site/): what its exporter makes of the approved bank.

The platform that builds the site checks the format itself (`study check`, in
deploy-lsat-pages.yml). This suite needs only Python, and holds what the platform
cannot know: that nothing of the bank is lost, and that an explanation names the
choice it means after the choices are shuffled.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "backend" / "law_ai" / "lsat" / "services" / "data"


def items(name: str) -> list[dict]:
    content = json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))
    return content["items"] if isinstance(content, dict) else content


@pytest.fixture(scope="module")
def course() -> dict:
    done = subprocess.run(
        [sys.executable, str(ROOT / "lsat-site" / "course.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


@pytest.fixture(scope="module")
def bank() -> dict[str, dict]:
    return {q["id"]: q for s in ("lr", "rc", "lg") for q in items(f"{s}_bank")}


def test_the_whole_approved_bank_is_there(course, bank):
    questions = {q["id"]: q for q in course["questions"]}
    assert questions.keys() == bank.keys()
    for name, question in questions.items():
        right = [i for i, option in enumerate(question["options"]) if option.get("right")]
        assert right == ["ABCDE".index(bank[name]["correct"])], name
    reviewed = {
        file.stem
        for file in (DATA / "library").glob("*.md")
        if re.search(r"^status: reviewed$", file.read_text(encoding="utf-8"), re.MULTILINE)
    }
    lessons = {lesson["id"] for lesson in course["lessons"]}
    assert reviewed <= lessons
    assert {c["id"] for c in course["concepts"]} == {c["id"] for c in items("concepts")}
    assert len(course["essays"]) == len(items("writing_prompts"))


def test_an_explanation_names_choices_by_reference(course):
    """A letter left in the text would name the wrong choice after shuffling."""
    left = []
    for question in course["questions"]:
        if question.get("keep"):
            continue  # its choices stay in order, as its letters are also names
        texts = [question["why"], *(step["text"] for step in question.get("steps", []))]
        for text in texts:
            text = re.sub(r"\|[^|\n]*→[^|\n]*\|", "|", text)
            left += [
                f"{question['id']}: …{text[max(0, m.start() - 30) : m.end() + 30]}…"
                for m in re.finditer(r"(?<![\w.:'’|])[B-E](?![\w'’.])", text)
            ]
    assert not left, "\n".join(left)


def test_letters_that_are_names_keep_their_order(course):
    kept = {q["id"] for q in course["questions"] if q.get("keep")}
    comparative = {p["id"] for p in items("passages") if p.get("passage_b")}
    assert comparative, "the bank has comparative passages"
    assert {q["id"] for q in course["questions"] if q.get("passage") in comparative} <= kept
    assert len(kept) < len(course["questions"]) / 5, "keeping the order should stay rare"


def test_logic_games_do_not_count(course):
    weights = {o["id"]: o.get("weight") for o in course["objectives"]}
    assert all((weight == 0) == name.startswith("lg-") for name, weight in weights.items())
    for exam in course["exams"]:
        assert all(p["topic"] != "LG" for s in exam["sections"] for p in s["pick"])


def test_the_guide_begins_with_the_test_itself(course):
    assert course["lessons"][0]["id"] == "lsat-exam-architecture"


def test_the_release_is_pinned():
    lock = (ROOT / "lsat-site" / "study.lock").read_text(encoding="utf-8")
    assert re.search(r"^STUDY_URL=https://github\.com/\S+/download/v[\d.]+/\S+$", lock, re.MULTILINE)
    assert re.search(r"^STUDY_SHA256=[0-9a-f]{64}$", lock, re.MULTILINE)
