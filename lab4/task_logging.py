SEPARATOR = "=" * 60


def log_task_start(task_name):
    print(f"{SEPARATOR}\n{task_name}\n{SEPARATOR}")


def log_inputs(**inputs):
    print("Inputs:")
    for name, value in inputs.items():
        print(f"  {name}: {value!r}")


def log_output(output):
    print(f"Output:")
    print(f"  {output!r}")
