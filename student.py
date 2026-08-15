import json


#here we first convert all the json contents into a list of dictionary then append the new dictionary then rewrite to the json file
def add_student(id, name, marks):
    student = {
        "id": id,
        "name": name,
        "marks": marks
    }

    try:
        with open("student.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        data = []

    data.append(student)

    with open("student.json", "w") as file:
        json.dump(data, file, indent=4)


def get_students():
    try:
        with open("student.json", "r") as file:
            data = json.load(file)

        print(data)

    except FileNotFoundError:
        print("No students found")


def find_student(id):
    try:
        with open("student.json", "r") as file:
            data = json.load(file)

        for student in data:
            if student["id"] == id:
                print(student)
                return

        print("Student not found")

    except FileNotFoundError:
        print("No students found")


def delete_student(id):
    try:
        with open("student.json", "r") as file:
            data = json.load(file)

        for student in data:
            if student["id"] == id:
                data.remove(student)

                with open("student.json", "w") as file:
                    json.dump(data, file, indent=4)

                print("Student deleted")
                return

        print("Student not found")

    except FileNotFoundError:
        print("No students found")