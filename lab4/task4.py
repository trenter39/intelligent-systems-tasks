import math
from task_logging import log_inputs, log_output, log_task_start

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @staticmethod
    def m_to_cm(meters):
        return meters * 100
    
    def circumference(self):
        return 2 * math.pi * self.radius
    
    def area(self):
        return math.pi * pow(self.radius, 2)
    
def run_task():
    radius_m = 2.5
    log_task_start("Task 4: Calculate circle measurements")
    log_inputs(radius_meters=radius_m)

    radius_cm = Circle.m_to_cm(radius_m)
    circle = Circle(radius_cm)

    log_output({
        "radius_cm": circle.radius,
        "circumference_cm": f"{circle.circumference():.2f}",
        "area_cm2": f"{circle.area():.2f}",
    })


if __name__ == "__main__":
    run_task()