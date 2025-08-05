from engine.core import SimulationEngine

def test_rollback():
    engine = SimulationEngine()
    engine.update_state("player1", "move_up")
    engine.update_state("player2", "move_left")
    state_before = dict(engine.state)
    rollback_time = engine.history[0][0]
    engine.update_state("player1", "move_down")
    engine.rollback(rollback_time)
    assert engine.state == state_before
