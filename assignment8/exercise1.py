class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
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
h=Elevator(1, 10)
h.go_to_floor(5)
h.go_to_floor(1)