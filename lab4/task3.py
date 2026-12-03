from task_logging import log_inputs, log_output, log_task_start


class A:
    """Class A"""
    def __init__(self, a = 'a'):
        self.a = a
    
    def set_a(self, a):
        self.a = a

    def get_a(self):
        return self.a
    
def run_task():
    method_value = "Value set by class method"
    direct_value = "Value set by direct access"
    log_task_start("Task 3: Access and modify a class attribute")
    log_inputs(method_value=method_value, direct_value=direct_value)

    a1 = A()
    a1.set_a(method_value)

    a2 = A()
    a2.a = direct_value
    log_output({
        "class_documentation": A.__doc__,
        "value_set_by_method": a1.get_a(),
        "value_set_directly": a2.a,
    })


if __name__ == "__main__":
    run_task()