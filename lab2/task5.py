from task_logging import log_inputs, log_output, log_task_start


def infinite(lst, tries):
    for i in range(tries):
        yield lst[i % len(lst)]

input_list = [1, 3, 2, 7]
tries = 6


def run_task():
    log_task_start("Task 5: Yield values repeatedly from a list")
    log_inputs(input_list=input_list, tries=tries)
    log_output(list(infinite(input_list, tries)))


if __name__ == "__main__":
    run_task()