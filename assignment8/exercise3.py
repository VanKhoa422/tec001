class Elevator:
    def __init__(self, bottom, top):
        self.bottom =bottom
        self.top = top
        self.current_floor = bottom
    def floor_up(self):
        if self.current_floor < self.top:
            self.current_floor += 1
            print("The elevator is now on floor", self.current_floor)
    def floor_down(self):
        if self.current_floor > self.bottom:
            self.current_floor -= 1
            print("The elevator is now on floor", self.current_floor)
    def go_to_floor(self, destination):
        while self.current_floor < destination:
            self.floor_up()
        while self.current_floor > destination:
            self.floor_down()
class Building:
    def __init__(self, bottom, top, elevator_count):
        self.bottom = bottom
        self.top = top
        self.elevators = []
        for i in range(elevator_count):
            elevator = Elevator(bottom, top)
            self.elevators.append(elevator)
    def run_elevator(self, elevator_number, destination):
        elevator = self.elevators[elevator_number - 1]
        elevator.go_to_floor(destination)
    def fire_alarm(self):
        self.run_elevator(1, 1)
        self.run_elevator(2,1)
        self.run_elevator(3,1)
h=Building(1, 10, 3)
h.run_elevator(3, 5)
h.run_elevator(2, 10)
h.fire_alarm()