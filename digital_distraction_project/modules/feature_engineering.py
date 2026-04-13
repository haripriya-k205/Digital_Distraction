def create_features(df):

    # Total screen time
    df['total_screen_time'] = (
        df['social_media_hours'] +
        df['entertainment_hours']
    )

    # Productive ratio
    df['productive_ratio'] = df['study_hours'] / (
        df['study_hours'] + df['total_screen_time']
    )

    # Distraction ratio
    df['distraction_ratio'] = df['total_screen_time'] / (
        df['study_hours'] + df['total_screen_time']
    )

    return df