import math

import joblib
import pandas as pd
from preprocess import preprocess_data
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import train_test_split
df = pd.read_csv("data/students.csv")
df = preprocess_data(df)
X = df.drop(columns=["ExamScore"])
y = df["ExamScore"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
model.fit(X_train, y_train)
joblib.dump(model, "models/model.pkl")
predictions = model.predict(X_test)
results = pd.DataFrame({
    "Actual": y_test,
    "Predicted": predictions
})

print("\nPrediction Results")
print(results)

mae = mean_absolute_error(y_test, predictions)

print("MAE:", mae)
mse = mean_squared_error(y_test, predictions)

print("MSE:", mse)
r2 = r2_score(y_test, predictions)

print("R2:", r2)
rmse = math.sqrt(mse)

print("RMSE:", rmse)