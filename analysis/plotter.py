# analysis/plotter.py

import matplotlib.pyplot as plt

def plot_results(normal, tsn):
    """
    Plots comparison graph
    """
    plt.plot(normal, label="Normal WSN")
    plt.plot(tsn, label="TSN WSN")
    plt.xlabel("Packets")
    plt.ylabel("Latency")
    plt.title("TSN vs Normal WSN")
    plt.legend()
    plt.savefig("results/comparison.png")
    plt.show()