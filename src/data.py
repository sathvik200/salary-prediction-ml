import pandas as pd

def dataset():
    df = pd.read_csv('data/salary_data.csv')
    return df