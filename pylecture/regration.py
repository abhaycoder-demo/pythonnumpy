import pandas as pd
from sklearn.linear_model import LinearRegression
X = [
    [500],
    [700],
    [900],
    [1100],
    [1300]
]
y = [100, 150, 200, 250, 300]
model = LinearRegression()
model.fit(X, y)
rent = model.predict([[1000]])
print(rent)