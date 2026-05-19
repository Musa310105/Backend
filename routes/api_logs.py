from flask import Blueprint, request, jsonify

from services.log_pipeline import process_log

api_logs_bp = Blueprint("api_logs", __name__)


@api_logs_bp.route("/api/logs", methods=["POST"])
def receive_log():

    log_data = request.json

    result = process_log(log_data)

    return jsonify(result)