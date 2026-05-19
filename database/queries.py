from database.db import get_connection


# 🔹 GEM LOGS
def insert_log(log):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO logs (
            user_id,
            timestamp,
            ip,
            country,
            city,
            device,
            device_id,
            device_type,
            browser,
            os,
            user_agent,
            event_type,
            login_status,
            login_duration_ms,
            mfa_required,
            mfa_success,
            mfa_duration_ms,
            failed_attempts_before_success,
            session_id,
            session_duration_minutes
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
    """, (

        log["user_id"],
        log["timestamp"],
        log["ip"],
        log["country"],
        log["city"],
        log["device"],
        log["device_id"],
        log["device_type"],
        log["browser"],
        log["os"],
        log["user_agent"],
        log["event_type"],
        log["login_status"],
        log["login_duration_ms"],
        log["mfa_required"],
        log["mfa_success"],
        log["mfa_duration_ms"],
        log["failed_attempts_before_success"],
        log["session_id"],
        log["session_duration_minutes"]

    ))

    conn.commit()
    cursor.close()
    conn.close()


# 🔹 GEM ALERTS
def insert_alert(user_id, threat_score, explanation, threat_level, country):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO alerts (
            user_id,
            threat_score,
            explanation,
            threat_level,
            country
        )
        VALUES (%s, %s, %s, %s, %s)
    """, (
        user_id,
        threat_score,
        explanation,
        threat_level,
        country
    ))

    conn.commit()
    cursor.close()
    conn.close()


# 🔹 HENT ALLE ALERTS
def get_alerts():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM alerts
        ORDER BY created_at DESC
    """)

    alerts = cursor.fetchall()

    cursor.close()
    conn.close()

    return alerts


# 🔹 HENT ALLE LOGS
def get_logs():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM logs
        ORDER BY timestamp DESC
    """)

    logs = cursor.fetchall()

    cursor.close()
    conn.close()

    return logs


# 🔹 STATS
def get_stats():

    conn = get_connection()
    cursor = conn.cursor()

    # 🔹 Total logs
    cursor.execute("SELECT COUNT(*) FROM logs")
    total_logs = cursor.fetchone()[0]

    # 🔹 Total alerts
    cursor.execute("SELECT COUNT(*) FROM alerts")
    total_alerts = cursor.fetchone()[0]

    # 🔹 Safe logins
    safe_logins = total_logs - total_alerts

    stats = {
        "total_logs": total_logs,
        "total_alerts": total_alerts,
        "safe_logins": safe_logins,
        "suspicious_logins": total_alerts
    }

    cursor.close()
    conn.close()

    return stats


# 🔹 HENT LOGS FOR BRUGER
def get_logs_by_user(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM logs
        WHERE user_id = %s
        ORDER BY timestamp DESC
    """, (user_id,))

    logs = cursor.fetchall()

    cursor.close()
    conn.close()

    return logs


# 🔹 HENT ALERTS FOR BRUGER
def get_alerts_by_user(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM alerts
        WHERE user_id = %s
        ORDER BY created_at DESC
    """, (user_id,))

    alerts = cursor.fetchall()

    cursor.close()
    conn.close()

    return alerts


# 🔹 DELETE ALERT
def delete_alert(alert_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM alerts
        WHERE id = %s
    """, (alert_id,))

    conn.commit()

    cursor.close()
    conn.close()


# 🔹 DELETE LOG
def delete_log(log_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM logs
        WHERE id = %s
    """, (log_id,))

    conn.commit()

    cursor.close()
    conn.close()