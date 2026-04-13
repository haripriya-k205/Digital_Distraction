import pandas as pd

def analyze_behavior(df):

    results = {}

    # Average study time
    results["avg_study_hours"] = round(df["study_hours"].mean(), 2)

    # Average distraction (social + entertainment)
    results["avg_distraction"] = round(
        (df["social_media_hours"] + df["entertainment_hours"]).mean(), 2
    )

    # Most common time of usage
    time_map = {0: "morning", 1: "afternoon", 2: "night"}
    most_time = df["time_of_day"].mode()[0]
    results["most_active_time"] = time_map.get(most_time, "unknown")

    # Productivity trend
    results["avg_productivity"] = round(df["productivity_score"].mean(), 2)

    return results