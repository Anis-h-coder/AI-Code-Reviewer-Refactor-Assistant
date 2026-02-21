def calculate_score(static_data, security_issues):
    score = 100

    if static_data["avg_complexity"] > 10:
        score -= 20
    elif static_data["avg_complexity"] > 5:
        score -= 10

    if static_data["maintainability"] < 60:
        score -= 20
    elif static_data["maintainability"] < 75:
        score -= 10

    score -= security_issues * 5

    return max(score, 0)