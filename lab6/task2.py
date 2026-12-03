import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from task_logging import log_inputs, log_output, log_task_start

def read_data_create_pie(file_path):
    df = pd.read_csv(file_path)
    plt.pie(df['Percentage'], labels=df['Category'])
    plt.axis('equal')
    plt.show()

file_path = Path(__file__).resolve().parent / "file.csv"


def run_task():
    log_task_start("Task 2: Create a pie chart from the CSV data")
    log_inputs(file_path=file_path)
    read_data_create_pie(file_path)
    log_output(f"Displayed pie chart using {file_path}")


if __name__ == "__main__":
    run_task()