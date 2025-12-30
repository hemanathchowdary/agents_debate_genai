class Coordinator:
    def __init__(self, max_rounds=8):
        assert max_rounds == 8
        self.max_rounds = max_rounds
        self.turn = 1
        self.order = ['Scientist', 'Philosopher']
        self.used_texts = []

    def expected_agent(self):
        idx = (self.turn + 1) % 2
        return self.order[idx]

    def validate_and_register_turn(self, agent_name, text):
        expected = self.expected_agent()
        if agent_name != expected:
            raise RuntimeError(f'Out-of-order: expected {expected} got {agent_name}')
        n = ' '.join(text.lower().split())
        for t in self.used_texts:
            if n == t or n in t or t in n:
                raise RuntimeError('Rejected repeated argument')
        self.used_texts.append(n)
        self.turn += 1

def coordinator_node(state):
    coord = state.setdefault('_coord_obj', Coordinator())
    agent = state['current_agent']
    text = state.get('last_output', '')
    coord.validate_and_register_turn(agent, text)
    state['next'] = 'memory'
    return state
