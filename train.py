import joblib
from sklearn.linear_model import LinearRegression






X = [
    [500, 1],
    [600, 2],
    [700, 2],
    [800, 3],
    [900, 3],
    [1000, 4]
]

y = [1000000, 1200000, 1400000,
     1600000, 1800000, 2000000]

model = LinearRegression()
model.fit(X, y)

joblib.dump( model, "model.pkl") 

print("model trained and saved successfully")