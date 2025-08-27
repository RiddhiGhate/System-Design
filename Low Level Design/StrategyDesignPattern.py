from abc import ABC, abstractmethod

# Strategy Interface
class DriveStrategy(ABC):
    @abstractmethod
    def drive(self):
        pass


# Concrete Strategies
class NormalDrive(DriveStrategy):
    def drive(self):
        print("Driving with normal strategy.")


class SportsDrive(DriveStrategy):
    def drive(self):
        print("Driving with sports strategy (high performance).")


class OffRoadDrive(DriveStrategy):
    def drive(self):
        print("Driving with off-road strategy (rough terrain).")


# Context (Base Vehicle)
class Vehicle:
    def __init__(self, drive_strategy: DriveStrategy):
        self.drive_strategy = drive_strategy

    def drive(self):
        self.drive_strategy.drive()


# Concrete Vehicles
class SportsVehicle(Vehicle):
    def __init__(self):
        super().__init__(SportsDrive())


class PassengerVehicle(Vehicle):
    def __init__(self):
        super().__init__(NormalDrive())


class OffRoadingVehicle(Vehicle):
    def __init__(self):
        super().__init__(OffRoadDrive())


# ---- Client Code ----
if __name__ == "__main__":
    v1 = SportsVehicle()
    v1.drive()  # Uses SportsDrive

    v2 = PassengerVehicle()
    v2.drive()  # Uses NormalDrive

    v3 = OffRoadingVehicle()
    v3.drive()  # Uses OffRoadDrive

    # Bonus: You can change strategy at runtime
    v2.drive_strategy = SportsDrive()
    v2.drive()  # Passenger vehicle now drives like a sports car!
