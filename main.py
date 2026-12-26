from src.data_loader import load_courses

def main():
    courses = load_courses("data/sample_courses.json")
    print("Welcome to SagePlan!")
    print("Total courses: " + str(len(courses)))
    for i in courses:
        print(i["code"])
        
if __name__ == "__main__":
    main()