class Car:
    def drive(self):
        print("Car is running")

class Bike:
    def drive(self):
        print("Bike is running")

class Bus:
    def drive(self):
        print("Bus is running")

class VehicleFactory:
    def getVehicle(self,t):
        if t=="car":
            return Car()
        elif t=="bike":
            return Bike()
        elif t=="bus":
            return Bus()
        else:
            return None

f=VehicleFactory()
a=f.getVehicle("car")
b=f.getVehicle("bike")
c=f.getVehicle("bus")
a.drive()
b.drive()
c.drive()