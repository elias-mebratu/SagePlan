from src.data_loader import load_courses
from src.course_service import find_course
from src.course_service import build_course_index, find_course_fast

def main():
    courses = load_courses("data/courses.json")
    print("Welcome to SagePlan!")
    print("Total courses: " + str(len(courses)))
    for i in courses:
        print(i["code"])
        
    course_code = input("Enter course code: ")
    result = find_course(courses,course_code)
    
    if result is not None:
        print(result["title"])
    else:
        print("Course not found")  
        
    courses = load_courses("data/courses.json")

    course_index = build_course_index(courses)

course_code = input("Enter course code: ") 
if __name__ == "__main__":
    main()