from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

def train_model(df):

    X = df.drop("productivity_score", axis=1)
    y = df["productivity_score"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor()
    model.fit(X_train, y_train)

    joblib.dump(model, "models/productivity_model.pkl")

    return model


def load_model():
    return joblib.load("models/productivity_model.pkl")

def predict(model, input_data):
    prediction = model.predict([input_data])
    return round(prediction[0], 2)