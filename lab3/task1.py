import re, os
from pathlib import Path
from task_logging import log_inputs, log_output, log_task_start

def show_result(func):
    def wrapper(filename):
        long_word = func(filename)
        file_name = os.path.basename(filename)
        return f"The most long word in {file_name} is {long_word}"
    return wrapper

@show_result
def find_long_word(filename):
    long_word = ""

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            words = re.findall(r"\b\w+\b", line)
            for word in words:
                if len(word) > len(long_word):
                    long_word = word
    return long_word

lab_directory = Path(__file__).resolve().parent
file_paths = (
    lab_directory / "t1files" / "file1.txt",
    lab_directory / "t1files" / "file2.txt",
)


def run_task():
    log_task_start("Task 1: Find the longest word in each file")
    log_inputs(filenames=file_paths)
    log_output([find_long_word(filename) for filename in file_paths])


if __name__ == "__main__":
    run_task()