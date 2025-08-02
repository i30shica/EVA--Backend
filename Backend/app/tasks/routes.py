from flask import Blueprint, request, jsonify
from datetime import datetime
from app.models import db, Task

tasks_bp = Blueprint("task", __name__)

@tasks_bp.route("/add", methods=["POST"])
def add_task():
    data = request.get_json()
    title = data.get("title")
    due_date_str = data.get("due_date")

    try:
        due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
    except Exception:
        return jsonify({"error": "Invalid or missing due_date. Format: YYYY-MM-DD"}), 400

    task = Task(title=title, due_date=due_date, completed=False)
    db.session.add(task)
    db.session.commit()

    return jsonify({"message": "Task added", "task": task.to_dict()}), 201

@tasks_bp.route("/all", methods=["GET"])
def get_all_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks]), 200

@tasks_bp.route("/complete/<int:task_id>", methods=["PUT"])
def complete_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"message": "Task not found"}), 404

    task.completed = True
    db.session.commit()
    return jsonify({"message": "Task marked as completed", "task": task.to_dict()}), 200

@tasks_bp.route("/", methods=["GET"])
def get_tasks_by_date():
    date_str = request.args.get("date")
    if not date_str:
        return jsonify({"error": "Date parameter is required in format YYYY-MM-DD"}), 400

    try:
        date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD"}), 400

    tasks = Task.query.filter(
        Task.due_date >= datetime.combine(date, datetime.min.time()),
        Task.due_date <= datetime.combine(date, datetime.max.time())
    ).all()

    return jsonify([task.to_dict() for task in tasks]), 200
