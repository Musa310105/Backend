from flask import Blueprint, request, jsonify

from database.queries import insert_log, insert_alert

login_bp = Blueprint("login", __name__)


@login_bp.route("/login", methods=["POST"])
def login():

    data = request.json

    user_id = data.get("user_id")
    password = data.get("password")

    # ✅ NORMAL LOGIN
    if password == "1234":

        log = {
            "user_id": user_id,
            "timestamp": "2026-05-12 13:00:00",
            "ip": "192.168.1.50",
            "country": "Denmark",
            "device": "known_device",
            "browser": "Chrome",
            "os": "Windows",
            "event_type": "login_success",
            "login_status": "success"
        }

        insert_log(log)

        return jsonify({
            "message": "Login successful",
            "user_id": user_id
        })

    # 🚨 HACKER ALERT
    explanation = [
        "Multiple failed login attempts",
        "Wrong password detected",
        "Possible brute force attack"
    ]

    insert_alert(
        user_id,
        100,
        ", ".join(explanation),
        "HIGH",
        "Russia"
    )

    return jsonify({
        "message": "Invalid credentials"
    }), 401