import re

def user_input_node(state):
    if not state.get('topic'):
        raw = input('Enter topic for debate: ')
        topic = re.sub(r'\s+', ' ', raw.strip())
    else:
        topic = state['topic']
    if len(topic) < 5 or len(topic) > 300:
        raise ValueError('Topic length invalid')
    state['topic'] = topic
    state['round'] = 1
    state['current_agent'] = 'Scientist'
    state['memory'] = {'turns': [], 'summary': ''}
    state['last_output'] = ''
    state['next'] = 'agent'
    return state
