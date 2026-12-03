import math
from task_logging import log_inputs, log_output, log_task_start

class Point:
    def __init__(self, x, y):
        if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
            raise TypeError("Error: Point coordinates must be numbers!")
        
        self.x = x
        self.y = y

    def show(self):
        return [self.x, self.y]
    
    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def dist(self, other_point):
        return math.sqrt(pow(other_point.x - self.x, 2) + pow(other_point.y - self.y, 2))
    
def run_task():
    p1_start = (3, 4)
    p2_start = (0, 0)
    movement = (-4, 3)
    log_task_start("Task 2: Move points and calculate their distance")
    log_inputs(p1=p1_start, p2=p2_start, p1_movement=movement)

    p1 = Point(*p1_start)
    p2 = Point(*p2_start)
    initial_positions = {"p1": p1.show(), "p2": p2.show()}
    p1.move(*movement)

    log_output({
        "initial_positions": initial_positions,
        "p1_after_moving": p1.show(),
        "distance": p1.dist(p2),
    })


if __name__ == "__main__":
    run_task()