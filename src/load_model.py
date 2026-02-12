import pickle

def load_saved_model():
    with open('models/salary_model.pkl', 'rb') as f:
        model = pickle.load(f)
    return model

