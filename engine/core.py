import time

class SimulationEngine:
    def __init__(self):
        self.state = {}
        self.history = []

    def update_state(self, player_id, action):
        self.state[player_id] = action
        self.history.append((time.time(), dict(self.state)))
        if len(self.history) > 100:
            self.history.pop(0)

    def rollback(self, timestamp):
        for t, state in reversed(self.history):
            if t <= timestamp:
                self.state = state
                return state
        return self.state
