import os
from pathlib import Path
from task_logging import log_inputs, log_output, log_task_start

def show_result(func):
    def wrapper(filename):
        letters_count = func(filename)
        file_name = os.path.basename(filename)
        return f"Letters count for {file_name}: {letters_count}"
    return wrapper

@show_result
def count_letters(filename):
    result = {}
    alphabet = {chr(i) for i in range(65, 91)} | {chr(i) for i in range(97, 123)}

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            count = 0
            for char in line:
                if char in alphabet:
                    count += 1
            result[count] = line.strip()
    return result

lab_directory = Path(__file__).resolve().parent
file_paths = (
    lab_directory / "t2files" / "file1.txt",
    lab_directory / "t2files" / "file2.txt",
)


def run_task():
    log_task_start("Task 2: Count letters in each file")
    log_inputs(filenames=file_paths)
    log_output([count_letters(filename) for filename in file_paths])


if __name__ == "__main__":
    run_task()