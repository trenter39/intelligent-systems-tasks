import os
from pathlib import Path
import runpy


def main():
    lab_directory = Path(__file__).resolve().parent
    original_directory = Path.cwd()
    os.chdir(lab_directory)

    try:
        for task_file in ("task1-5.py", "task6-7.py"):
            runpy.run_path(str(lab_directory / task_file), run_name="__main__")
    finally:
        os.chdir(original_directory)


if __name__ == "__main__":
    main()
