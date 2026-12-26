import json

def load_courses(file_path):
    with open(file_path,"r") as file:
        courses = json.load(file)
     
    return courses