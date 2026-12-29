from src.prerequisite_service import evaluate_prerequisites
from src.prerequisite_service import get_missing_prerequisites
from src.prerequisite_service import recommend_pathway 
from src.prerequisite_service import explain_prerequisites


def test_and_prerequisites():
    prerequisites = {
        "operator": "AND",
        "requirements": ["PO-CSCI054", "PO-CSCI062"]
    }

    completed_courses = {"PO-CSCI054", "PO-CSCI062"}

    assert evaluate_prerequisites(
        prerequisites, completed_courses
    ) is True
    
prerequisites = [
    ["PO-CSCI054", "PO-CSCI062"],
    ["HM-CSCI070", "HM-MATH055"]
]

print(get_missing_prerequisites(
    prerequisites, {"PO-CSCI054"}
))


print(get_missing_prerequisites(
    prerequisites, set()
))

# Test 3: Fully completed first pathway
print(get_missing_prerequisites(
    prerequisites, {"PO-CSCI054", "PO-CSCI062"}
))
def test_recommend_shortest_pathway():
    assert recommend_pathway([{"A", "B"}, {"C"}]) == {"C"}
def test_recommend_satisfied_pathway():
    assert recommend_pathway([{"A"},set()]) == set()
def test_recommend_tie():
    assert recommend_pathway([{"A", "B"}, {"A","B"}]) == {"A","B"}
def test_recommend_empty_pathways():
    assert recommend_pathway([]) == None

def test_missing_prerequisites_partial():
    prerequisites = [["A", "B"], ["C", "D"]]

    assert get_missing_prerequisites(
        prerequisites, {"A"}
    ) == [{"B"}, {"C", "D"}]


def test_missing_prerequisites_none_completed():
    prerequisites = [["A", "B"], ["C", "D"]]

    assert get_missing_prerequisites(
        prerequisites, set()
    ) == [{"A", "B"}, {"C", "D"}]


def test_missing_prerequisites_satisfied():
    prerequisites = [["A", "B"], ["C", "D"]]

    assert get_missing_prerequisites(
        prerequisites, {"A", "B"}
    ) == [set(), {"C", "D"}]
    
    
def test_explain_prerequistes_not_satisfied():
    result = explain_prerequisites(
        [["A","B"],["C","D"]],{"A"}
        
        )
    
    assert result == {
        "eligible": False,
        "missing_pathways":[{"B"},{"C","D"}],
        "recommended_pathway": {"B"}
    }
    
def test_explain_prerequisites_satisfied():
    result = explain_prerequisites(
        [["A", "B"], ["C", "D"]],
        {"A", "B"}
    )

    assert result == {
        "eligible": True,
        "missing_pathways": [set(), {"C", "D"}],
        "recommended_pathway": set()
    }


def test_explain_no_prerequisites():
    result = explain_prerequisites([], set())

    assert result == {
        "eligible": True,
        "missing_pathways": [],
        "recommended_pathway": None
    }