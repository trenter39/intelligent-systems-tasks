import random, pickle
from pathlib import Path
from task_logging import log_inputs, log_output, log_task_start

def save_random_list(filename):
    random_list = [random.randint(1, 100) for _ in range(5)]

    with open(filename, "wb") as f:
        pickle.dump(random_list, f)
    return random_list

def fetch_sum_list(filename):
    list_sum = 0

    with open(filename, "rb") as f:
        fetch_list = pickle.load(f)

    for num in fetch_list:
        if  0 <= num <= 10:
            list_sum += num
    return list_sum

def write_to_file(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(str(data))

lab_directory = Path(__file__).resolve().parent
bin_file_path = lab_directory / "t3files" / "data.bin"
result_txt_file_path = lab_directory / "t3files" / "result.txt"


def run_task():
    log_task_start("Task 3: Save a random list and sum its small numbers (0-10) to a text file")
    log_inputs(binary_file=bin_file_path, result_file=result_txt_file_path)
    data = save_random_list(bin_file_path)
    fetch_data = fetch_sum_list(bin_file_path)
    write_to_file(result_txt_file_path, fetch_data)
    log_output({"generated_list": data, "sum": fetch_data})


if __name__ == "__main__":
    run_task()