# models/node.py

import random
from config import MIN_DELAY, MAX_DELAY

class Node:
    def __init__(self, node_id):
        # Unique ID for each node
        self.node_id = node_id

    def send_packet_normal(self):
        """
        Simulates sending a packet in a normal WSN
        - Random delay
        - Possible collision/loss
        """
        delay = random.uniform(MIN_DELAY, MAX_DELAY)
        return delay

    def send_packet_tsn(self):
        """
        TSN transmission
        - Fixed delay (deterministic)
        """
        delay = MIN_DELAY  # constant delay
        return delay