class Spaceship:
    def __init__(self, spaceship_id, name, type_, status="доступный"):
        self.spaceship_id = spaceship_id
        self.name = name
        self.type_ = type_
        self.status = status
    def update_status(self, new_status):
        self.status = new_status

class Mission:
    def __init__(self, mission_id, name, goal, status="планируемый"):
        self.mission_id = mission_id
        self.name = name
        self.goal = goal
        self.status = status
        self.spaceships = []
    def add_spaceship(self, spaceship):
        self.spaceships.append(spaceship)

class CrewMember:
    def __init__(self, member_id, name, role):
        self.member_id = member_id
        self.name = name
        self.role = role

# Проверка класса Spaceship
ship1 = Spaceship(1, "Звезда", "исследовательский")
ship2 = Spaceship(2, "Гром", "боевой")

# Изменяем статус первого корабля
ship1.update_status("в миссии")

# Проверка класса Mission
mission1 = Mission(1, "Исследование Марса", "исследование")
mission1.add_spaceship(ship1)
mission1.add_spaceship(ship2)

# Проверка класса CrewMember
crew1 = CrewMember(1, "Алексей", "капитан")
crew2 = CrewMember(2, "Иван", "инженер")
crew3 = CrewMember(3, "Пётр", "пилот")

# Вывод результатов
print("Корабли:")
print(ship1.name, ship1.status)
print(ship2.name, ship2.status)

print("Миссия:")
print(mission1.name, mission1.status)
print("Количество кораблей:", len(mission1.spaceships))

print("Экипаж:")
print(crew1.name, crew1.role)
print(crew2.name, crew2.role)
print(crew3.name, crew3.role)