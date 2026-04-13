def generate_insights(data, score):

    insights = []

    if data['social_media_hours'] > 4:
        insights.append("⚠️ High social media usage detected")

    if data['study_hours'] < 3:
        insights.append("📉 Low study time — increase focus")

    if data['time_of_day'] == 2:
        insights.append("🌙 Night usage may reduce productivity")

    if score > 80:
        insights.append("✅ Excellent productivity level")

    elif score < 50:
        insights.append("❗ Productivity is low — reduce distractions")

    return insights