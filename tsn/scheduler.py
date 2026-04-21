# tsn/scheduler.py

from config import TIME_SLOT, CYCLE

class TSNScheduler:
    def __init__(self):
        pass

    def can_transmit(self, node_id, current_time):
        """
        Checks if a node can transmit in this time slot
        
        TSN logic:
        Each node gets a fixed time window
        """
        slot_start = node_id * TIME_SLOT
        slot_end = slot_start + TIME_SLOT

        # Use modulo to repeat cycle
        if slot_start <= (current_time % CYCLE) < slot_end:
            return True
        
        return False