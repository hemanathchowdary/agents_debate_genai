# nodes/judge_node.py
from pathlib import Path
try:
    import ollama
    _OLLAMA_AVAILABLE = True
except Exception:
    _OLLAMA_AVAILABLE = False

class Judge:
    def __init__(self, model='llama3'):
        self.model = model

    def judge(self, memory, topic="Debate Topic"):
        turns = memory.get('turns', [])
        if not turns:
            return {'summary': '', 'winner': 'Tie', 'reason': 'No arguments provided'}

        # Build structured debate summary
        summary_lines = [f"R{idx+1} {t['agent']}: {t['text']}" for idx, t in enumerate(turns)]
        summary_text = "\n".join(summary_lines)

        # Build LLM prompt
        prompt = f"""
You are a debate judge. Here is a structured debate:

Topic: {topic}

Debate transcript:
{summary_text}

Task:
- Summarize the debate in 2-3 sentences.
- Declare the winner (choose one of the agents).
- Provide a concise, logical reason for your decision.

Respond in JSON format:
{{"summary": "...", "winner": "...", "reason": "..."}}
"""

        # Call Ollama LLM
        if _OLLAMA_AVAILABLE:
            try:
                res = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
                # Extract text safely
                msg = res.get('message') or res.get('response') or res
                if isinstance(msg, dict):
                    text = msg.get('content') or msg.get('text') or str(msg)
                else:
                    text = str(msg)
                import json
                return json.loads(text)
            except Exception:
                pass

        # Fallback if Ollama not available
        return {'summary': summary_text, 'winner': turns[0]['agent'], 'reason': 'Fallback: default first agent'}

def judge_node(state):
    memory = state.get('memory', {'turns': []})
    topic = state.get('topic', 'Debate Topic')
    j = state.setdefault('_judge_obj', Judge())
    verdict = j.judge(memory, topic=topic)
    state['verdict'] = verdict
    state['next'] = None
    return state