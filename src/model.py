from sklearn.linear_model import LinearRegression
from src.data import dataset
import pickle

def train_model():
    df = dataset()
    x = df["experience"].values.reshape(-1, 1)
    y = df["salary"]
    regressor = LinearRegression()
    regressor.fit(x,y)
    return regressor

def save_model(regressor):
    with open('models/salary_model.pkl', 'wb') as f:
        pickle.dump(regressor, f)
