from task_logging import log_inputs, log_output, log_task_start


def get_even_numbers_from_list(numbers_list):
    return [number for number in numbers_list if number % 2 == 0]

numbers = [1, 2, 3, 4, 5, 6]


def run_task():
    log_task_start("Task 2: Get even numbers from a list")
    log_inputs(numbers_list=numbers)
    log_output(get_even_numbers_from_list(numbers))


if __name__ == "__main__":
    run_task()