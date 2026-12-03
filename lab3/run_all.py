from task1 import run_task as run_task1
from task2 import run_task as run_task2
from task3 import run_task as run_task3
from task4 import run_task as run_task4
from task5 import run_task as run_task5


def main():
    for run_task in (run_task1, run_task2, run_task3, run_task4, run_task5):
        run_task()


if __name__ == "__main__":
    main()
