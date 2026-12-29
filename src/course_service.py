def find_course(courses, courses_code):
    for course in courses:
        if course["code"].strip().upper() == courses_code.strip().upper():
            return course
    return None


def build_course_index(courses):
    course_index = {}
    for course in courses:
        code = course["code"].strip().upper()
        course_index[code] = course

        return course_index


def find_course_fast(course_index, course_code):
    code = course_code.strip().upper()
    return course_index.get(code)
