# runs the full simulation
# This file stores all simulation parameters in one place

NUM_NODES = 5          # number of sensor nodes
SIMULATION_TIME = 100  # total time steps

# TSN parameters
TIME_SLOT = 5          # time allocated per node
CYCLE = NUM_NODES * TIME_SLOT  # full TSN cycle

# Network parameters
MIN_DELAY = 0.01       # min delay (normal WSN)
MAX_DELAY = 0.2        # max delay
PACKET_LOSS_PROB = 0.1 # probability of packet loss (non-TSN)