# create class Car
class Car:
    # method to describe how the car moves
    def move(self):
        print("The car drives on the road.")

# create class Boat
class Boat:
    # method to describe how the boat moves
    def move(self):
        print("The boat sails on water.")

# create class Drone
class Drone:
    # method to describe how the drone moves
    def move(self):
        print("The drone flies in the sky.")

# function that calls the move() method
def start_trip(vehicle):
    vehicle.move()

# create one object for each class
car = Car()
boat = Boat()
drone = Drone()

# call start_trip() for each object
start_trip(car)
start_trip(boat)
start_trip(drone)
