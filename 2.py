class Transport:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Autobus(Transport):
    pass

class Transport:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
    
    def seating_capacity(self, capacity):
        return f"Вместимость одного автобуса {self.name}  {capacity} пассажиров"


class Autobus(Transport):
    def seating_capacity(self, capacity=50):
        return f"Вместимость одного автобуса {self.name}: {capacity} пассажиров"


# Запрашиваем данные у пользователя
print("=== СОЗДАНИЕ АВТОБУСА ===")
name = input("Введите название автобуса: ")
max_speed = int(input("Введите максимальную скорость: "))
mileage = int(input("Введите пробег: "))

# Создаем объект
autobus = Autobus(name, max_speed, mileage)

# Вызываем метод с разными параметрами
print("\n" + "="*50)
print("1. Вызов с значением по умолчанию (50):")
print(autobus.seating_capacity())

print("\n2. Вызов с другим значением:")
custom_capacity = int(input("Введите вместимость автобуса: "))
print(autobus.seating_capacity(custom_capacity))