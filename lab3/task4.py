import json
from pathlib import Path
from task_logging import log_inputs, log_output, log_task_start

def show_result_creation(func):
    def wrapper(filename):
        result_tuple = func(filename)
        return f"Tuple {result_tuple} is written to the {filename}"
    
    return wrapper

@show_result_creation
def create_tuple_file(filename):
    numbers = []

    while True:
        input_value = input("Please enter number (q to stop): ")
        if input_value.lower() == "q":
            break

        try:
            number = int(input_value)
            numbers.append(number)
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    result_tuple = tuple(numbers)
    with open(filename, "w") as f:
        json.dump(result_tuple, f)
    
    return result_tuple
    
def find_min_number(filename, resultfilename):
    with open(filename, "r") as f:
        num_tuple = json.load(f)

    if not num_tuple:
        return "Tuple is empty"
    
    min_num = min(num_tuple)

    with open(resultfilename, "w") as f:
        f.write(f"The minimum number of tuple: {min_num}")
    
    return f"The result is written in {resultfilename}"


lab_directory = Path(__file__).resolve().parent
file_path = lab_directory / "t4files" / "file.json"
result_path = lab_directory / "t4files" / "result.txt"

def run_task():
    log_task_start("Task 4: Create a tuple file and find its minimum")
    log_inputs(tuple_file=file_path, result_file=result_path)
    tuple_message = create_tuple_file(file_path)
    minimum_message = find_min_number(file_path, result_path)
    log_output({"tuple": tuple_message, "minimum": minimum_message})


if __name__ == "__main__":
    run_task()