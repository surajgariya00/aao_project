from aao.orchestrator.metrics import velocity, burndown_projection

def test_velocity_basic():
    issues = [
        {"id":"X-1","status":"done","story_points":5,"sprint":"S1"},
        {"id":"X-2","status":"done","story_points":8,"sprint":"S2"},
        {"id":"X-3","status":"done","story_points":3,"sprint":"S2"},
    ]
    v = velocity(issues)
    assert v["avg_velocity"] > 0

def test_burndown_projection():
    issues = [
        {"id":"X-1","status":"done","story_points":5},
        {"id":"X-2","status":"in_progress","story_points":8},
    ]
    b = burndown_projection(issues)
    assert b["total_sp"] == 13
