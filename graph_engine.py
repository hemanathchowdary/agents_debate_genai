# Minimal graph engine: nodes are functions accepting and returning a state dict.
from typing import Callable, Dict, Any

class Graph:
    def __init__(self):
        self.nodes = {}
        self.edges = {}
        self.entry = None

    def add_node(self, name: str, func: Callable[[Dict[str, Any]], Dict[str, Any]]):
        self.nodes[name] = func
        self.edges.setdefault(name, [])

    def set_entry(self, name: str):
        self.entry = name

    def add_edge(self, src: str, dst: str):
        self.edges.setdefault(src, []).append(dst)

    def run(self, initial_state: Dict[str, Any], logger=None) -> Dict[str, Any]:
        if self.entry is None:
            raise RuntimeError('Entry point not set')
        state = dict(initial_state)
        current = self.entry
        step = 0
        while current is not None:
            step += 1
            if logger:
                try:
                    logger.log_event('enter_node', {'node': current, 'step': step})
                except Exception:
                    pass
            func = self.nodes.get(current)
            if func is None:
                raise RuntimeError(f'No node named {current} registered')
            state = func(state)
            if logger:
                try:
                    logger.log_event('exit_node', {'node': current, 'step': step})
                except Exception:
                    pass
            nxt = state.pop('next', None)
            if nxt is not None:
                current = nxt
                continue
            outs = self.edges.get(current, [])
            if len(outs) == 1:
                current = outs[0]
            else:
                current = None
        return state
