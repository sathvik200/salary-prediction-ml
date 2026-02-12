from data import dataset
from model import train_model
import matplotlib.pyplot as plt

df = dataset()
regressor = train_model()
x = df["experience"].values.reshape(-1, 1)
y = df["salary"]
y_pred = regressor.predict(x)

# plt.scatter(df['experience'], df['salary'])
# plt.xlabel('Experience')
# plt.ylabel('Actual Salary')
# plt.title('Experience vs Salary')
# plt.show()

plt.plot(df['experience'], y_pred, color='red')
plt.scatter(df['experience'], df['salary'])
plt.xlabel('Experience')
plt.ylabel('Salary')
plt.title('Predicted Salary vs Experience')
plt.show()