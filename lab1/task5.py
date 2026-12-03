from task_logging import log_inputs, log_output, log_task_start


def get_students_with_high_gpa(students):
    high_gpa_students = []

    for student in students:
        if student["gpa"] > 4.5:
            full_name = student["first_name"] + " " + student["last_name"]
            high_gpa_students.append(full_name)

    return high_gpa_students

student1 = {
    "first_name": "Danylo",
    "last_name": "Maksymenko",
    "gpa": 4.7
}

student2 = {
    "first_name": "John",
    "last_name": "Doe",
    "gpa": 3.4
}

student3 = {
    "first_name": "Milena",
    "last_name": "Bridge",
    "gpa": 4.6
}

students = [student1, student2, student3]


def run_task():
    log_task_start("Task 5: Find students with GPA above 4.5")
    log_inputs(students=students, gpa_threshold=4.5)
    log_output(get_students_with_high_gpa(students))


if __name__ == "__main__":
    run_task()