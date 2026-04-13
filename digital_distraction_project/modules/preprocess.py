import pandas as pd

FILE_PATH = "data/usage_data.csv"

def load_data():
    df = pd.read_csv(FILE_PATH)

    # Convert categorical to numeric
    df['time_of_day'] = df['time_of_day'].map({
        'morning': 0,
        'afternoon': 1,
        'night': 2
    })

    # Remove missing values
    df = df.dropna()

    return df