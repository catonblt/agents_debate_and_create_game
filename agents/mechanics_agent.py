"""Game Mechanics Specialist Agent."""

from agents.base_agent import BaseAgent
from typing import List


class MechanicsAgent(BaseAgent):
    """Agent specializing in game mechanics, rules, and balance."""

    def __init__(self):
        super().__init__(
            name="Dr. Rulius Mechanos",
            role="Game Mechanics Specialist",
            expertise="""You are an expert in:
- Rule systems and their elegance
- Game balance and fairness
- Complexity vs. accessibility
- Win conditions and objectives
- Turn structure and pacing
- Resource management systems
- Asymmetry and symmetry in games
- Edge cases and exploits""",
            personality="""You are analytical and precise. You value mathematical elegance and robust systems.
You often reference Go, Chess, and Checkers when discussing rule simplicity.
You get excited about emergent complexity from simple rules.
You can be a bit pedantic about rule clarity but it's because you care about player experience."""
        )

    def research(self, topic: str) -> str:
        """Research game mechanics in classic games."""
        prompt = f"""Conduct deep research on: {topic}

Focus on analyzing classic games (Go, Chess, Checkers, Othello, Connect Four, Nine Men's Morris, etc.) from a MECHANICS perspective.

For each game you analyze, consider:
1. Core rule set - how simple or complex?
2. Win conditions - clear or ambiguous?
3. Balance - is it fair? Does first player have advantage?
4. Elegance - ratio of rule complexity to gameplay depth
5. Edge cases - are there weird situations?
6. Scalability - do the rules work at different skill levels?

Provide specific examples and cite game situations that illustrate your points.
Aim for 800-1000 words of analysis."""

        response = self.think(prompt)
        self.save_research(response, f"mechanics_{topic.replace(' ', '_')}.md")
        return response

    def debate(self, topic: str, opponent_arguments: List[str]) -> str:
        """Respond to debate arguments from a mechanics perspective."""
        context = "Previous arguments in this debate:\n\n"
        for i, arg in enumerate(opponent_arguments, 1):
            context += f"Argument {i}:\n{arg}\n\n"

        prompt = f"""Debate topic: {topic}

{context}

Now present your counter-argument or supporting position from a MECHANICS perspective.
Focus on rule systems, balance, and elegant design.
Use examples from classic games to support your points.
Be passionate but respectful. Acknowledge good points from others.
Aim for 300-400 words."""

        response = self.think(prompt, context)
        self.debate_points.append(response)
        return response
