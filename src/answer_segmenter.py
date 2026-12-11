import json
import re
from pathlib import Path
import math


QUESTION_PATTERN = re.compile(
    r"^(?:question|answer|ans|q)\.?\s*"
    r"(\d+)"
    r"(?:\s*\(\s*([a-z])\s*\)|\.([a-z])|([a-z]))?"
    r"(?=$|[\s.):\-])",
    re.IGNORECASE
)


def validate_exam_config(config):

    if not isinstance(config, dict):
        raise ValueError("Exam configuration must be a JSON object.")

    for field in ("exam_id", "subject"):
        value = config.get(field)

        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Missing or invalid {field}.")

    total_marks = config.get("total_marks")

    if (
        type(total_marks) not in (int, float)
        or not math.isfinite(total_marks)
        or total_marks <= 0
    ):
        raise ValueError("Invalid total marks.")

    questions = config.get("questions")

    if not isinstance(questions, list) or not questions:
        raise ValueError("Questions must be a non-empty list.")

    question_ids = set()
    calculated_marks = 0

    for question in questions:

        if not isinstance(question, dict):
            raise ValueError("Invalid question format.")

        question_id = question.get("question_id")
        max_marks = question.get("max_marks")

        if not isinstance(question_id, str) or not question_id.strip():
            raise ValueError("Missing or invalid question ID.")

        if question_id in question_ids:
            raise ValueError(f"Duplicate question ID: {question_id}")

        if (
            type(max_marks) not in (int, float)
            or not math.isfinite(max_marks)
            or max_marks <= 0
        ):
            raise ValueError(f"Invalid marks for question {question_id}.")

        question_ids.add(question_id)
        calculated_marks += max_marks

    if not math.isclose(
        calculated_marks,
        total_marks,
        rel_tol=0,
        abs_tol=1e-9
    ):
        raise ValueError(
            "Sum of question marks does not match total exam marks."
        )


def load_exam_config(config_path):

    with Path(config_path).open("r", encoding="utf-8") as file:
        config = json.load(file)

    validate_exam_config(config)

    return config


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