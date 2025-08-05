from network.sync import SyncProtocol

class GameClient:
    def __init__(self):
        self.protocol = SyncProtocol()
        self.local_state = {}

    def receive_update(self, data):
        self.local_state = self.protocol.deserialize(data)
        print("Updated local state:", self.local_state)
