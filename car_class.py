# Assignment - Car Class


class Car:
    def __init__(self, brand, speed=0):
        self.brand = brand
        self.speed = speed

    def accelerate(self, amount):
        self.speed = self.speed + amount
        print(self.brand, "speed:", self.speed)

    def brake(self, amount):
        self.speed = self.speed - amount
        if self.speed < 0:
            self.speed = 0
        print(self.brand, "speed:", self.speed)


# --- Test Cases ---
my_car = Car("Toyota")
print("Starting speed:", my_car.speed)

my_car.accelerate(30)
my_car.accelerate(20)
my_car.brake(15)
my_car.brake(100)  # Should stop at 0, never go below 0
