from task_logging import log_inputs, log_output, log_task_start


def split_string_into_char_lists(strings_list):
    result_lists = []

    for text in strings_list:
        char_list = []
        for character in text:
            char_list.append(character)

        result_lists.append(char_list)

    return result_lists

strings_list = ['test', 'qwerty']


def run_task():
    log_task_start("Task 4: Split each string into a list of characters")
    log_inputs(strings_list=strings_list)
    log_output(split_string_into_char_lists(strings_list))


if __name__ == "__main__":
    run_task()