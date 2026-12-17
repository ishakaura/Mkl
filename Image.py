
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Training data
X = np.array([[1], [2], [3], [4], [5], [6]])
y = np.array([20, 30, 40, 50, 60, 70])

# Create regression model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Predict marks
hours = float(input("Enter study hours: "))

prediction = model.predict([[hours]])

print("Predicted Marks:", prediction[0])

# Plot graph
plt.scatter(X, y, color="blue", label="Actual Data")
plt.plot(X, model.predict(X), color="red",
         label="Regression Line")

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Linear Regression Analysis")
plt.legend()
plt.show()
