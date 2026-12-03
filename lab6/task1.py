import numpy as np
from task_logging import log_inputs, log_output, log_task_start

def create_array():
    return np.arange(50, 91, 2)


def run_task():
    log_task_start("Task 1: Create an array of even numbers")
    log_inputs(start=50, stop=90, step=2)
    log_output(create_array())


if __name__ == "__main__":
    run_task()