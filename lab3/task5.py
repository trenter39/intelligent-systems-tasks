from pathlib import Path
from task_logging import log_inputs, log_output, log_task_start

directory_name = 'test_dir'
file_name = 'test_file.txt'
lab_directory = Path(__file__).resolve().parent

def run_task():
    log_task_start("Task 5: Create, read, and remove a file")
    log_inputs(directory=directory_name, filename=file_name, content="Python")
    directory_path = lab_directory / directory_name
    file_path = directory_path / file_name
    directory_path.mkdir(exist_ok=True)
    file_path.write_text("Python")
    content = file_path.read_text()
    file_path.unlink()
    directory_path.rmdir()
    log_output(content)


if __name__ == "__main__":
    run_task()