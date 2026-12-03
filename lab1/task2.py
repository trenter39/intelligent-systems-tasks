from task_logging import log_inputs, log_output, log_task_start


def get_names_with_true_status(users_list):
    names_with_true_status = []
    
    for user in users_list:
        if user['status']:
            names_with_true_status.append(user['name'])

    return names_with_true_status

user1 = {
    "status": True,
    "name": "Daniel"
}

user2 = {
    "status": False,
    "name": "Artemio"
}

user3 = {
    "status": True,
    "name": "Martin"
}

users = [user1, user2, user3]


def run_task():
    log_task_start("Task 2: Get names of users with true status")
    log_inputs(users_list=users)
    log_output(get_names_with_true_status(users))


if __name__ == "__main__":
    run_task()