from flask import Flask, jsonify, request, abort
from main import Spaceship, Mission

app = Flask(__name__)

# Списки для хранения объектов
spaceships = []
missions = []

# Преобразование корабля в JSON
def spaceship_to_dict(spaceship):
    return {
        "spaceship_id": spaceship.spaceship_id,
        "name": spaceship.name,
        "type": spaceship.type_,
        "status": spaceship.status
    }

# Преобразование миссии в JSON
def mission_to_dict(mission):
    return {
        "mission_id": mission.mission_id,
        "name": mission.name,
        "goal": mission.goal,
        "status": mission.status,
        "spaceships": [
            spaceship.spaceship_id
            for spaceship in mission.spaceships
        ]
    }

# Получение JSON из запроса
def get_request_data():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        abort(400, description="Некорректные JSON-данные")

    return data

# Поиск корабля по ID
def find_spaceship(spaceship_id):
    for spaceship in spaceships:
        if spaceship.spaceship_id == spaceship_id:
            return spaceship

    abort(404, description="Космический корабль не найден")

# Поиск миссии по ID
def find_mission(mission_id):
    for mission in missions:
        if mission.mission_id == mission_id:
            return mission

    abort(404, description="Миссия не найдена")

# ЭТАП 1. Главный маршрут
@app.route("/api/v1", methods=["GET"])
def home():
    return "Сервер работает!", 200

# ЭТАП 2. Получение списка кораблей
@app.route("/api/v1/spaceships", methods=["GET"])
def get_spaceships():
    return jsonify([
        spaceship_to_dict(spaceship)
        for spaceship in spaceships
    ]), 200

# ЭТАП 2. Добавление нового корабля
@app.route("/api/v1/spaceships", methods=["POST"])
def add_spaceship():
    data = get_request_data()

    # Проверяем, что получен JSON-объект
    if not isinstance(data, dict):
        abort(400, description="Некорректные данные корабля")

    # Проверяем обязательные поля
    if (
        not isinstance(data.get("spaceship_id"), int)
        or isinstance(data.get("spaceship_id"), bool)
        or not isinstance(data.get("name"), str)
        or not data["name"].strip()
        or not isinstance(data.get("type"), str)
        or not data["type"].strip()
    ):
        abort(400, description="Некорректные данные корабля")

    new_spaceship = Spaceship(
        data["spaceship_id"],
        data["name"],
        data["type"],
        data.get("status", "available")
    )

    spaceships.append(new_spaceship)

    return jsonify(spaceship_to_dict(new_spaceship)), 201

# ЭТАП 2. Изменение статуса корабля
@app.route(
    "/api/v1/spaceships/<int:spaceship_id>/status",
    methods=["PUT"]
)
def update_spaceship_status(spaceship_id):
    data = get_request_data()

    if not isinstance(data.get("status"), str) or not data["status"].strip():
        abort(400, description="Некорректный статус")

    spaceship = find_spaceship(spaceship_id)
    spaceship.update_status(data["status"])

    return jsonify(spaceship_to_dict(spaceship)), 200

# ЭТАП 2. Удаление корабля
@app.route(
    "/api/v1/spaceships/<int:spaceship_id>",
    methods=["DELETE"]
)
def delete_spaceship(spaceship_id):
    spaceship = find_spaceship(spaceship_id)
    spaceships.remove(spaceship)

    return jsonify({
        "message": "Космический корабль удалён"
    }), 200

# ЭТАП 3. Получение списка миссий
@app.route("/api/v1/missions", methods=["GET"])
def get_missions():
    return jsonify([
        mission_to_dict(mission)
        for mission in missions
    ]), 200

# ЭТАП 3. Создание новой миссии
@app.route("/api/v1/missions", methods=["POST"])
def add_mission():
    data = get_request_data()

    if (
        not isinstance(data.get("mission_id"), int)
        or isinstance(data.get("mission_id"), bool)
        or not isinstance(data.get("name"), str)
        or not data["name"].strip()
        or not isinstance(data.get("goal"), str)
        or not data["goal"].strip()
    ):
        abort(400, description="Некорректные данные миссии")

    new_mission = Mission(
        data["mission_id"],
        data["name"],
        data["goal"],
        data.get("status", "planned")
    )

    missions.append(new_mission)

    return jsonify(mission_to_dict(new_mission)), 201

# ЭТАП 3. Добавление корабля к миссии
@app.route(
    "/api/v1/missions/<int:mission_id>/spaceships/<int:spaceship_id>",
    methods=["POST"]
)
def assign_spaceship(mission_id, spaceship_id):
    mission = find_mission(mission_id)
    spaceship = find_spaceship(spaceship_id)

    mission.add_spaceship(spaceship)

    return jsonify(mission_to_dict(mission)), 200

# ЭТАП 4. Обработка ошибки 400
@app.errorhandler(400)
def bad_request(error):
    return jsonify({
        "error": error.description
    }), 400

# ЭТАП 4. Обработка ошибки 404
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": error.description
    }), 404

# Запуск сервера
if __name__ == "__main__":
    app.run(debug=True)