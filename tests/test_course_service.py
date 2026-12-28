from src.course_service import build_course_index, find_course_fast

def test_find_existing_course():
    courses = [
        {
            "code":"CSCI140 PO",
            "title":"Algorithms"
        }
        
        
    ]
    course_index = build_course_index(courses)
    result = find_course_fast(course_index,"CSCI140 PO")
    assert result["title"] == "Algorithms"
    
    
    
def test_find_missing_course():
    courses = [
        {
            "code": "CSCI140 PO",
            "title": "Algorithms"
        }
    ]

    course_index = build_course_index(courses)

    result = find_course_fast(course_index, "CS999")

    assert result is None
    
def test_find_lowercase_course():
    courses = [
        {
            "code": "CSCI140 PO",
            "title": "Algorithms"
        }
    ]

    course_index = build_course_index(courses)
    result = find_course_fast(course_index, "csci140 po")

    assert result["title"] == "Algorithms"
    

    