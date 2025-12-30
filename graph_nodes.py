from nodes.user_input_node import user_input_node
from nodes.agent_node import AgentNode
from nodes.coordinator_node import coordinator_node as coord_node
from nodes.memory_node import memory_node as mem_node
from nodes.judge_node import judge_node as judge_n

agent_a = AgentNode('Scientist', 'persona_templates/scientist.txt', seed=0)
agent_b = AgentNode('Philosopher', 'persona_templates/philosopher.txt', seed=0)

def agent_node(state):
    mem = state.get('memory', {'turns': []})
    mem_slice = {'turns': mem.get('turns', [])[-2:], 'summary': mem.get('summary', '')}
    agent_name = state['current_agent']
    if agent_name == 'Scientist':
        text = agent_a.respond(state['topic'], mem_slice, state['round'])
    else:
        text = agent_b.respond(state['topic'], mem_slice, state['round'])
    state['last_output'] = text
    state['next'] = 'coordinator'
    return state

input_node = user_input_node
coordinator_node = coord_node
memory_node = mem_node
judge_node = judge_n
