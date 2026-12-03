import numpy as np
import matplotlib.pyplot as plt
from task_logging import log_inputs, log_output, log_task_start


def run_task():
    log_task_start("Task 4: Plot the cosine function")
    log_inputs(start=0, stop=10, points=51, color="green")
    t = np.linspace(0, 10, 51)
    f = np.cos(t)
    log_output(f"Displayed cosine function plot")
    # log_output({"x_coordinates": t, "y_coordinates": f})

    plt.plot(t, f, color='green')
    plt.title("Graph of f(t)")
    plt.xlabel("Values of t")
    plt.ylabel("Values of f")
    plt.xlim(0.5, 9.5)
    plt.ylim(-2.5, 2.5)
    plt.show()


if __name__ == "__main__":
    run_task()