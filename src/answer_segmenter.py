import json
import re
from pathlib import Path


QUESTION_PATTERN = re.compile(
    r"^(?:question|answer|ans|q)\.?\s*"
    r"(\d+)"
    r"(?:\s*\(\s*([a-z])\s*\)|\.([a-z])|([a-z]))?"
    r"(?=$|[\s.):\-])",
    re.IGNORECASE
)


def load_exam_config(config_path):
    with Path(config_path).open(
        "r", encoding="utf-8"
    ) as file:
        return json.load(file)


def detect_question(text):
    match = QUESTION_PATTERN.match(text.lstrip())

    if not match:
        return None

    number = match.group(1)

    subquestion = (
        match.group(2)
        or match.group(3)
        or match.group(4)
        or ""
    )

    return number + subquestion.lower()


def segment_answers(document, exam_config):

    valid_questions = {
        question["question_id"]
        for question in exam_config["questions"]
    }

    answers = []
    unassigned = []
    review_flags = []

    current_answer = None

    for page in document["pages"]:

        for region in page["regions"]:

            text = region["text"]

            source_region = {
                **region,
                "page_number": page["page_number"]
            }

            question_id = detect_question(text)

            if question_id is not None:

                if question_id not in valid_questions:

                    review_flags.append({
                        "reason": "Invalid question ID",
                        "question_id": question_id,
                        "region": source_region
                    })

                    current_answer = None
                    unassigned.append(source_region)
                    continue

                current_answer = {
                    "question_id": question_id,
                    "regions": []
                }

                answers.append(current_answer)

            if current_answer is None:
                unassigned.append(source_region)

            else:
                current_answer["regions"].append(
                    source_region
                )

    for answer in answers:
        answer["answer_text"] = "\n".join(
            region["text"]
            for region in answer["regions"]
        )

    return {
        "exam_id": exam_config["exam_id"],
        "answers": answers,
        "unassigned_regions": unassigned,
        "review_flags": review_flags
    }