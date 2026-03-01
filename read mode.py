import json


def save_grades_to_json(filename, grades_dict):
    with open(filename, 'w') as file:
        json.dump(grades_dict, file, indent=4)



def load_grades_from_json(filename):
    with open(filename, 'r') as file:
        return json.load(file)



student_grades = {
    "Rahul": {"Math": 85, "Science": 90, "English": 78},
    "Priya": {"Math": 92, "Science": 88, "English": 95},
    "Amit": {"Math": 76, "Science": 82, "English": 80}
}


save_grades_to_json("grades.json", student_grades)


loaded_grades = load_grades_from_json("grades.json")


print("\nStudent Average Scores:")
for student, subjects in loaded_grades.items():
    average = sum(subjects.values()) / len(subjects)
    print(f"{student}: {average:.2f}")