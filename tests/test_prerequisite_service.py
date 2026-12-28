from src.prerequisite_service import evaluate_prerequisites


def test_and_prerequisites():
    prerequisites = {
        "operator": "AND",
        "requirements": ["PO-CSCI054", "PO-CSCI062"]
    }

    completed_courses = {"PO-CSCI054", "PO-CSCI062"}

    assert evaluate_prerequisites(
        prerequisites, completed_courses
    ) is True