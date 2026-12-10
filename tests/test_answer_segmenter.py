from src.answer_segmenter import (
    detect_question,
    segment_answers,
    load_exam_config
)


def test_question_detection():
    assert detect_question("Q1(a)") == "1a"
    assert detect_question("Ans 1.b") == "1b"
    assert detect_question("Question 2") == "2"
    assert detect_question("Q1B") == "1b"


def test_numbered_points():
    assert detect_question("1. First advantage") is None
    assert detect_question("2. Second advantage") is None
    assert detect_question("Thrashing occurs when") is None


def test_answer_segmentation():
    exam_config = load_exam_config(
        "config/exam_config.json"
    )

    document = {
        "pages": [
            {
                "page_number": 1,
                "regions": [
                    {"region_id": 1, "text": "Roll No. 15"},
                    {"region_id": 2, "text": "Q1(a)"},
                    {"region_id": 3, "text": "Thrashing occurs when"},
                    {"region_id": 4, "text": "1. Frequent page faults"},
                    {"region_id": 5, "text": "2. Low CPU utilization"}
                ]
            },
            {
                "page_number": 2,
                "regions": [
                    {"region_id": 1, "text": "System throughput reduces."},
                    {"region_id": 2, "text": "Q1(b) Paging is a technique."},
                    {"region_id": 3, "text": "Q2"},
                    {"region_id": 4, "text": "CPU scheduling"},
                    {"region_id": 5, "text": "Q5"},
                    {"region_id": 6, "text": "Unknown answer"},
                    {"region_id": 7, "text": "Q1(a)"},
                    {"region_id": 8, "text": "Another attempt"}
                ]
            }
        ]
    }

    result = segment_answers(document, exam_config)

    answers = result["answers"]

    assert len(answers) == 4

    assert [a["question_id"] for a in answers] == [
        "1a", "1b", "2", "1a"
    ]

    assert "System throughput reduces." in answers[0]["answer_text"]

    assert "2. Low CPU utilization" in answers[0]["answer_text"]

    assert "Paging is a technique." in answers[1]["answer_text"]

    assert len(result["unassigned_regions"]) == 3

    assert len(result["review_flags"]) == 1

    assert result["review_flags"][0]["question_id"] == "5"

    assert answers[0]["regions"][-1]["page_number"] == 2