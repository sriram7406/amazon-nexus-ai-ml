import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

data = pd.read_csv("data/inventory_prediction/inventory_data.csv")

data["date"] = pd.to_datetime(data["date"])
data = data.sort_values("date").reset_index(drop=True)
data["day_number"] = range(len(data))

X = data[["day_number"]]
y = data["units_sold"]

X_train = X.iloc[:10]
X_test = X.iloc[10:]

y_train = y.iloc[:10]
y_test = y.iloc[10:]

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))

print("Inventory Model Evaluation")
print("--------------------------")
print("Actual sales:", list(y_test))
print("Predicted sales:", np.round(predictions, 2))
print("Mean Absolute Error:", round(mae, 2))
print("Root Mean Squared Error:", round(rmse, 2))