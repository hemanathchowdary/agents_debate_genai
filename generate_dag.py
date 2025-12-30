from graphviz import Digraph

def generate_dag():
    dot = Digraph("Multi-Agent Debate DAG", format="svg")

    dot.node("Input", "UserInput")
    dot.node("Agent", "Agent (Scientist / Philosopher)")
    dot.node("Coordinator", "Rounds Controller")
    dot.node("Memory", "Memory Node")
    dot.node("Judge", "Judge")

    dot.edge("Input", "Agent")
    dot.edge("Agent", "Coordinator")
    dot.edge("Coordinator", "Memory")
    dot.edge("Memory", "Agent", label="round < 8")
    dot.edge("Memory", "Judge", label="round = 8")

    dot.render("debate_dag")

if __name__ == "__main__":
    generate_dag()
