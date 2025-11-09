# class Car_Info:
#     def __init__(self, name, model, year):
#         self.name = name
#         self.model = model
#         self.year = year

#     def car_details(self):
#         return f"Car Name: {self.name}, Model: {self.model}, Year: {self.year}"
    
# class Electric_Car(Car_Info):
#     def __init__(self, name, model, year, battery_capacity):
#         super().__init__(name, model, year)
#         self.battery_capacity = battery_capacity

#     def car_details(self):
#         base_details = super().car_details()
#         return f"{base_details}, Battery Capacity: {self.battery_capacity} kWh"
    
# class Gasoline_Car(Electric_Car): #// its called multi-level inheritance
#     def __init__(self, name, model, year, battery_capacity, fuel_tank_capacity):
#         super().__init__(name, model, year, battery_capacity)
#         self.fuel_tank_capacity = fuel_tank_capacity

#     def car_details(self):
#         base_details = super().car_details()
#         return f"{base_details}, Fuel Tank Capacity: {self.fuel_tank_capacity} liters"
        

#comprehension
# squares = [x**2 for x in range(1, 11)]
# print(squares)
# even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
# print(even_squares)
dist = {x: x**2 for x in range(1, 11)}
print(dist)
