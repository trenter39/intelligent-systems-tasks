from task_logging import log_inputs, log_output, log_task_start


def generate_elements_in_range(input_list, start_index, end_index):
    if start_index > end_index:
        return
    if start_index >= len(input_list) or end_index >= len(input_list):
        return
    
    for index in range(start_index, end_index + 1):
        yield input_list[index]

example_list = ["Hello", 2, False, 3.14]
start = 1
end = 3


def run_task():
    log_task_start("Task 3: Yield list elements within an index range")
    log_inputs(input_list=example_list, start_index=start, end_index=end)
    log_output(list(generate_elements_in_range(example_list, start, end)))


if __name__ == "__main__":
    run_task()