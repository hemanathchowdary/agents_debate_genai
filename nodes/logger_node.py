import json
from datetime import datetime
from pathlib import Path

class Logger:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def _now(self):
        return datetime.utcnow().isoformat() + 'Z'

    def log_event(self, node, payload):
        entry = {'ts': self._now(), 'node': node, 'payload': payload}
        with open(self.path, 'a', encoding='utf-8') as fh:
            fh.write(json.dumps(entry, ensure_ascii=False) + '\n')
