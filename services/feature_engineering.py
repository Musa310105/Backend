def extract_features(log):

    features = {}

    # 🔴 Suspicious IP
    features["suspicious_ip"] = log["ip"] == "999.999.999.999"

    # 🔴 Unknown device
    features["unknown_device"] = log["device"] == "unknown_device"

    # 🔴 Outside working hours
    hour = int(log["timestamp"][11:13])

    features["outside_working_hours"] = (
        hour < 6 or hour > 22
    )

    # 🔴 Foreign country
    features["foreign_country"] = (
        log["country"] != "Denmark"
    )

    # 🔴 Tor browser
    features["tor_browser"] = (
        log["browser"] == "Tor Browser"
    )

    return features