def predict_anomaly(features):
    # Dummy score (ML teammate erstatter senere)
    
    score = 0.5

    if features.get("is_new_ip"):
        score += 0.2
    if features.get("login_outside_hours"):
        score += 0.2

    return min(score, 1.0)