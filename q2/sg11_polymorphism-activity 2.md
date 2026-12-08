## 1. Answer the following questions:
### a. What is duck typing, as explained in the video?
Duck typing is a Python concept where an object can be used based on the methods it has rather than its class or type. If an object has the required method, it can be used.
### b. What did the Car class need to have so it could work inside the same loop as Dog and Cat, even if it does not inherit from the Animal class?
The Car class needed to have the same method, **move()**, that the Dog and Cat have. This allows it to work in the same loop without inheriting from the Animal class.

## 2. [Code](https://github.com/fdcbarrio-spec/9berylliumcs3/blob/main/q2/sg11_polymorphism-activity%202.py)

## 3. How does the code in 2.2 demonstrate polymorphism?
The code demonstrates polymorphism because the same **start_trip()** function can work with different objects: Car, Boat, and Drone. Each object has its own version of the move() method, so calling the same function produces different outputs depending on the object.
