from task_logging import log_inputs, log_output, log_task_start


def generated_lists(step_list, elements_count):
    if elements_count < 0 or step_list is None: return

    all_generated_lists = []

    for step in step_list:
        current_list = [0]
        current_value, current_count = 0, 1
        while current_count < elements_count:
            current_value += step
            current_list.append(current_value)
            current_count += 1

        all_generated_lists.append(current_list)

    return all_generated_lists

steps = [2, 3]
count = 5


def run_task():
    log_task_start("Task 3: Generate lists using the provided step values")
    log_inputs(step_list=steps, elements_count=count)
    log_output(generated_lists(steps, count))


if __name__ == "__main__":
    run_task()