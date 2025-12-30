from pathlib import Path
import random

try:
    import ollama
    _OLLAMA_AVAILABLE = True
except Exception:
    _OLLAMA_AVAILABLE = False


class AgentNode:
    def __init__(self, name, persona_path, seed=0, model="llama3"):
        self.name = name
        self.persona = Path(persona_path).read_text()
        self.rng = random.Random(seed + hash(name))
        self.model = model

    def _build_prompt(self, topic, memory_slice, round_num):
        prev = "\n".join(
            f"{t['agent']}: {t['text']}" for t in memory_slice.get("turns", [])
        ) or "None"

        return f"""
You are {self.name} in a structured debate.

Persona:
{self.persona}

Debate topic:
{topic}

Relevant previous turns:
{prev}

Rules:
- Do not repeat earlier arguments
- Stay on topic
- 2–4 concise sentences
- One clear argument only

Your turn (Round {round_num}):
"""

    def respond(self, topic, memory, round_num):
        prompt = self._build_prompt(topic, memory, round_num)

        if _OLLAMA_AVAILABLE:
            try:
                res = ollama.chat(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                )

                # ✅ Correct extraction of assistant text
                text = res["message"]["content"]
                return text.strip()

            except Exception as e:
                # Fall back if Ollama fails mid-run
                pass

        # ✅ Deterministic fallback (for safety/testing)
        choices = [
            "it raises safety concerns.",
            "it needs principled oversight.",
            "overregulation could slow innovation.",
            "ethical trade-offs must be considered.",
        ]

        claim = self.rng.choice(choices)
        persona_line = (
            self.persona.splitlines()[0] if self.persona else self.name
        )

        return f"{persona_line} On '{topic}', {claim} (Round {round_num})"
