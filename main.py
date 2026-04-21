# all parameters (nodes, slots, etc.)
# main.py

from models.node import Node
from models.clock import GlobalClock
from models.network import Network
from tsn.scheduler import TSNScheduler
from analysis.metrics import *
from analysis.plotter import plot_results
from config import NUM_NODES, SIMULATION_TIME

# Initialize components
nodes = [Node(i) for i in range(NUM_NODES)]
clock = GlobalClock()
network = Network()
scheduler = TSNScheduler()

normal_latencies = []
tsn_latencies = []

# -----------------------------
# NORMAL WSN SIMULATION
# -----------------------------
for t in range(SIMULATION_TIME):
    for node in nodes:
        delay = node.send_packet_normal()
        result = network.transmit(delay)
        
        if result is not None:
            normal_latencies.append(result)

# -----------------------------
# TSN SIMULATION
# -----------------------------
for t in range(SIMULATION_TIME):
    current_time = clock.get_time()

    for node in nodes:
        if scheduler.can_transmit(node.node_id, current_time):
            delay = node.send_packet_tsn()
            result = network.transmit(delay)

            if result is not None:
                tsn_latencies.append(result)

    clock.tick()

# -----------------------------
# ANALYSIS
# -----------------------------
print("Normal Latency:", calculate_latency(normal_latencies))
print("TSN Latency:", calculate_latency(tsn_latencies))

print("Normal Jitter:", calculate_jitter(normal_latencies))
print("TSN Jitter:", calculate_jitter(tsn_latencies))

# -----------------------------
# PLOT RESULTS
# -----------------------------
plot_results(normal_latencies, tsn_latencies)# main.py

from models.node import Node
from models.clock import GlobalClock
from models.network import Network
from tsn.scheduler import TSNScheduler
from analysis.metrics import *
from analysis.plotter import plot_results
from config import NUM_NODES, SIMULATION_TIME

# Initialize components
nodes = [Node(i) for i in range(NUM_NODES)]
clock = GlobalClock()
network = Network()
scheduler = TSNScheduler()

normal_latencies = []
tsn_latencies = []

# -----------------------------
# NORMAL WSN SIMULATION
# -----------------------------
for t in range(SIMULATION_TIME):
    for node in nodes:
        delay = node.send_packet_normal()
        result = network.transmit(delay)
        
        if result is not None:
            normal_latencies.append(result)

# -----------------------------
# TSN SIMULATION
# -----------------------------
for t in range(SIMULATION_TIME):
    current_time = clock.get_time()

    for node in nodes:
        if scheduler.can_transmit(node.node_id, current_time):
            delay = node.send_packet_tsn()
            result = network.transmit(delay)

            if result is not None:
                tsn_latencies.append(result)

    clock.tick()

# -----------------------------
# ANALYSIS
# -----------------------------
print("Normal Latency:", calculate_latency(normal_latencies))
print("TSN Latency:", calculate_latency(tsn_latencies))

print("Normal Jitter:", calculate_jitter(normal_latencies))
print("TSN Jitter:", calculate_jitter(tsn_latencies))

# -----------------------------
# PLOT RESULTS
# -----------------------------
plot_results(normal_latencies, tsn_latencies)