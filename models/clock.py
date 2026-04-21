# models/clock.py

class GlobalClock:
    def __init__(self):
        # Global synchronized time
        self.time = 0

    def tick(self):
        """
        Advances the global clock
        """
        self.time += 1

    def get_time(self):
        """
        Returns current synchronized time
        """
        return self.time