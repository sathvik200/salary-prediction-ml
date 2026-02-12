def salary_prediction(model, years):
    prediction = model.predict([[years]])
    if prediction > 200:
        return [200]
    elif prediction < 15:
        return [15]
    else:
        return prediction
