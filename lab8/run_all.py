import os
from pathlib import Path
import runpy


def main():
    lab_directory = Path(__file__).resolve().parent
    original_directory = Path.cwd()
    os.chdir(lab_directory)

    try:
        task_files = (
            "task1.py",
            "task2.py",
            "task3.py",
            "task4.py",
            "task5.py",
            "task6.py",
            "task7.py",
            "task8_9_10.py",
            "task11.py",
        )
        for task_file in task_files:
            runpy.run_path(str(lab_directory / task_file), run_name="__main__")
    finally:
        os.chdir(original_directory)


if __name__ == "__main__":
    main()
