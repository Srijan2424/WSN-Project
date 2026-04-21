# analysis/metrics.py

import numpy as np

def calculate_latency(data):
    return np.mean(data)

def calculate_jitter(data):
    return np.std(data)

def packet_loss(sent, received):
    return (sent - received) / sent