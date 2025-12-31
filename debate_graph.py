from graph_engine import Graph
import graph_nodes as GN

def build_graph():
    g = Graph()
    g.add_node('input', GN.input_node)
    g.add_node('agent', GN.agent_node)
    g.add_node('coordinator', GN.coordinator_node)
    g.add_node('memory', GN.memory_node)
    g.add_node('judge', GN.judge_node)

    g.set_entry('input')
    g.add_edge('input', 'agent')
    g.add_edge('agent', 'coordinator')
    g.add_edge('coordinator', 'memory')
    g.add_edge('memory', 'judge')
    return g
