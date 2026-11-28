import pytest
import game.tactics as mod

CASES = [
    ("tac_overwatch_sweep", (1,)),
    ("tac_cover_version", (1,)),
    ("tac_action_atomic", (1,)),
    ("tac_turn_clock", (1,)),
    ("tac_hit_seed", (1,)),
    ("tac_event_order", (1,)),
    ("tac_tactics_graph", (1,)),
    ("load_tactics", (1,)),
    ("build_tactics", (1,)),
    ("resolve_tactics", (1,)),
    ("validate_tactics", (1,)),
    ("metrics_tactics", (1,)),
    ("audit_tactics", (1,)),
    ("fallback_tactics", (1,)),
    ("determinism_tactics", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
