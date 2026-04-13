import pandas as pd

FILE_PATH = "data/usage_data.csv"

def add_user_data(data_dict):

    df = pd.read_csv(FILE_PATH)

    new_data = pd.DataFrame([data_dict])

    df = pd.concat([df, new_data], ignore_index=True)

    df.to_csv(FILE_PATH, index=False)

    return "Data saved successfully!"