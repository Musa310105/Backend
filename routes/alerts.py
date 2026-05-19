from flask import Blueprint, jsonify

from database.queries import (
    get_alerts,
    get_alerts_by_user,
    delete_alert
)
alerts_bp = Blueprint("alerts", __name__)


@alerts_bp.route("/alerts", methods=["GET"])
def fetch_alerts():

    alerts = get_alerts()

    formatted_alerts = []

    for alert in alerts:

        formatted_alerts.append({
            "id": alert[0],
            "user_id": alert[1],
            "threat_score": alert[2],
            "explanation": alert[3],
            "created_at": str(alert[4]),
            "threat_level": alert[5],
            "country": alert[6]
        })

    return jsonify({
        "alerts": formatted_alerts
    })
@alerts_bp.route("/alerts/<user_id>", methods=["GET"])
def fetch_user_alerts(user_id):

    alerts = get_alerts_by_user(user_id)

    formatted_alerts = []

    for alert in alerts:

        formatted_alerts.append({
            "id": alert[0],
            "user_id": alert[1],
            "threat_score": alert[2],
            "explanation": alert[3],
            "created_at": str(alert[4]),
            "threat_level": alert[5],
            "country": alert[6]
        })

    return jsonify({
        "alerts": formatted_alerts
    })
@alerts_bp.route("/alerts/<int:alert_id>", methods=["DELETE"])
def remove_alert(alert_id):

    delete_alert(alert_id)

    return jsonify({
        "message": "Alert deleted successfully"
    })