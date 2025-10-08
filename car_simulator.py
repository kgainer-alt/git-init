# car_simulator.py
# Demonstrates Object-Oriented Programming principles

class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.is_running = False

    def start(self):
        if not self.is_running:
            print(f"{self.make} {self.model} starts.")
            self.is_running = True
        else:
            print(f"{self.make} {self.model} is already running.")

    def stop(self):
        if self.is_running:
            print(f"{self.make} {self.model} stops.")
            self.is_running = False
        else:
            print(f"{self.make} {self.model} is already off.")


# Inheritance: Car inherits from Vehicle
class Car(Vehicle):
    def __init__(self, make, model, fuel_capacity):
        super().__init__(make, model)
        self.fuel_capacity = fuel_capacity
        self.fuel_level = fuel_capacity
        self.speed = 0

    # Polymorphism: drive behaves differently for each type of Vehicle
    def drive(self, distance):
        if not self.is_running:
            print("Start the car first!")
            return
        fuel_needed = distance * 0.1
        if self.fuel_level >= fuel_needed:
            self.fuel_level -= fuel_needed
            self.speed = 60
            print(f"{self.make} {self.model} drives {distance} miles. Fuel left: {self.fuel_level:.1f}")
        else:
            print("Not enough fuel to complete the trip!")

    def refuel(self, amount):
        if self.fuel_level + amount <= self.fuel_capacity:
            self.fuel_level += amount
            print(f"Refueled {amount} gallons. Total fuel: {self.fuel_level:.1f}")
        else:
            print("Too much fuel! Tank would overflow.")


# Another subclass for polymorphism
class ElectricCar(Vehicle):
    def __init__(self, make, model, battery_level=100):
        super().__init__(make, model)
        self.battery_level = battery_level

    def drive(self, distance):
        if not self.is_running:
            print("Turn on the car first!")
            return
        battery_use = distance * 0.2
        if self.battery_level >= battery_use:
            self.battery_level -= battery_use
            print(f"{self.make} {self.model} drives {distance} miles. Battery: {self.battery_level:.1f}%")
        else:
            print("Battery too low to drive that far!")


# Example of program interaction
if __name__ == "__main__":
    gas_car = Car("Toyota", "Corolla", 12)
    tesla = ElectricCar("Tesla", "Model 3")

    gas_car.start()
    gas_car.drive(40)
    gas_car.refuel(3)
    gas_car.stop()

    print("\n--- Electric Car ---")
    tesla.start()
    tesla.drive(100)
    tesla.stop()

