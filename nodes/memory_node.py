from copy import deepcopy

class MemoryStore:
    def __init__(self):
        self.state = {'turns': [], 'summary': ''}

    def add_turn(self, round_num, agent, text):
        self.state['turns'].append({'round': round_num, 'agent': agent, 'text': text})
        self.state['summary'] = '\n'.join(
            f"R{t['round']} {t['agent']}: {' '.join(t['text'].split()[:10])}..." for t in self.state['turns']
        )

    def snapshot(self):
        return deepcopy(self.state)

    def get_relevant_memory_for(self, agent_name):
        return {'turns': self.state['turns'][-2:], 'summary': self.state['summary']}

def memory_node(state):
    store = state.setdefault('_mem_obj', MemoryStore())
    rnd = state['round']
    agent = state['current_agent']
    text = state.get('last_output', '')
    store.add_turn(rnd, agent, text)

    state['memory'] = store.snapshot()

    print(f"[Round {rnd}] {agent}: {text}")
    state['current_agent'] = 'Philosopher' if agent == 'Scientist' else 'Scientist'
    state['round'] = rnd + 1
    if state['round'] > 8:
        state['next'] = 'judge'
    else:
        state['next'] = 'agent'
    return state
