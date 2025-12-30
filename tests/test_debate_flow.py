from debate_graph import build_graph

def test_full_debate_runs():
    graph = build_graph()

    initial_state = {
        "topic": "Should AI be regulated like medicine?",
        "round": 0,
        "current_agent": "",
        "memory": {"turns": [], "summary": ""},
        "last_output": ""
    }

    final_state = graph.run(initial_state)

    # Judge must run
    assert "verdict" in final_state

    verdict = final_state["verdict"]
    assert verdict["winner"] in ("Scientist", "Philosopher", "Tie")

    # Exactly 8 rounds
    turns = final_state["memory"]["turns"]
    assert len(turns) == 8

    # Alternating agents
    for i, t in enumerate(turns):
        expected = "Scientist" if i % 2 == 0 else "Philosopher"
        assert t["agent"] == expected
