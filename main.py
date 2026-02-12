from src.model import train_model, save_model
from src.predict import salary_prediction
from src.load_model import load_saved_model

regressor = train_model()
save_model(regressor)

model = load_saved_model()

print(f"Predicted salary for 2.5 years is {salary_prediction(model, 2.5)[0]}K")
print(f"Predicted salary for 9 years is {salary_prediction(model, 9)[0]}K")
print(f"Predicted salary for 12 years is {salary_prediction(model, 12)[0]}K")
print(f"Predicted salary for 20 years is {salary_prediction(model, 20)[0]}K")

years = input("How many years experience?: ")
print(f"Predicted salary for {years} years is {salary_prediction(model, float(years))[0]}K")
