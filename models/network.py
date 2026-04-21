# models/network.py

import random
from config import PACKET_LOSS_PROB

class Network:
    def __init__(self):
        pass

    def transmit(self, delay):
        """
        Simulates network transmission
        - Adds packet loss in normal WSN
        """
        if random.random() < PACKET_LOSS_PROB:
            return None  # packet lost
        
        return delay