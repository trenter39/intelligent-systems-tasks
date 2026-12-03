from task_logging import log_inputs, log_output, log_task_start


def get_odd_numbers(input_list):
    return [number for number in input_list if 10 <= number <= 20 and number % 2 != 0]

example_list = [1, 11, 15, 90, 30]


def run_task():
    log_task_start("Task 4: Get odd numbers between 10 and 20")
    log_inputs(input_list=example_list)
    log_output(get_odd_numbers(example_list))


if __name__ == "__main__":
    run_task()