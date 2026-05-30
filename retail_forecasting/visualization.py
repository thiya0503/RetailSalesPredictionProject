import matplotlib.pyplot as plt

def plot_results(train, forecast):
    plt.figure(figsize=(10,5))

    plt.plot(train, label="Historical Sales")
    plt.plot(forecast, label="Forecasted Sales")

    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.title("Retail Sales Forecast")
    plt.legend()

    return plt