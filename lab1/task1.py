from task_logging import log_inputs, log_output, log_task_start


def medium_num_list_function(first_list, second_list):
    if len(first_list) < 3 or len(second_list) < 3: return
    return [first_list[1], second_list[1]]

numbers_list_a = [1, 2, 3]
numbers_list_b = [3, 4, 5]


def run_task():
    log_task_start("Task 1: Get the middle elements of two lists")
    log_inputs(first_list=numbers_list_a, second_list=numbers_list_b)
    log_output(medium_num_list_function(numbers_list_a, numbers_list_b))


if __name__ == "__main__":
    run_task()