import json

class SyncProtocol:
    def serialize(self, state):
        return json.dumps(state)

    def deserialize(self, data):
        return json.loads(data)
