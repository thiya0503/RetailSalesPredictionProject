from statsmodels.tsa.arima.model import ARIMA

def train_arima(data):
    model = ARIMA(data, order=(5,1,0))
    model_fit = model.fit()
    return model_fit

def forecast(model_fit, steps):
    forecast = model_fit.forecast(steps=steps)
    return forecast