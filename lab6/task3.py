import numpy as np
from task_logging import log_inputs, log_output, log_task_start

def shuffle_numbers(numbers):
    return np.random.permutation(numbers).tolist()

l1 = [1, 2, 3, 4, 5]


def run_task():
    log_task_start("Task 3: Shuffle a list of numbers")
    log_inputs(numbers=l1)
    log_output(shuffle_numbers(l1))


if __name__ == "__main__":
    run_task()