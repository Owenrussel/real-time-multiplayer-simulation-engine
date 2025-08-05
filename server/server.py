from engine.core import SimulationEngine
from network.sync import SyncProtocol

engine = SimulationEngine()
protocol = SyncProtocol()

def receive_action(player_id, action):
    engine.update_state(player_id, action)
    return protocol.serialize(engine.state)
