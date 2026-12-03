import random
from task_logging import log_inputs, log_output, log_task_start


def generate_random_numbers_list(length):
    if length < 0:
        return []
    
    return [random.random() for _ in range(length)]

size = 4


def run_task():
    log_task_start("Task 1: Generate a list of random numbers")
    log_inputs(length=size)
    log_output(generate_random_numbers_list(size))


if __name__ == "__main__":
    run_task()