import time
from debate_graph import build_graph
from nodes.logger_node import Logger

def main():
    ts = time.strftime('%Y%m%d_%H%M%S')
    logpath = f'debate_log_{ts}.jsonl'
    logger = Logger(logpath)

    graph = build_graph()
    initial_state = {'topic': '', 'round': 0, 'current_agent': '', 'memory': {'turns': [], 'summary': ''}, 'last_output': ''}
    final = graph.run(initial_state, logger=logger)

    print('\n[Judge] Summary:')
    print(final.get('verdict', {}))
    print(f'Log file: {logpath}')

if __name__ == '__main__':
    main()
