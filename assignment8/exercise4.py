import random
class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0
    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours
class race:
    def __init__ (self, name, dist, cars):
        self.name=name
        self.dist=dist
        self.cars=cars
    def hour_passes(self):

    def print__status(self):

    def race_finished(self):
        