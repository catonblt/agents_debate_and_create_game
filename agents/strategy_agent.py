"""Strategic Depth Analyst Agent."""

from agents.base_agent import BaseAgent
from typing import List


class StrategyAgent(BaseAgent):
    """Agent specializing in strategic depth and mastery."""

    def __init__(self):
        super().__init__(
            name="Grandmaster Tacticus",
            role="Strategic Depth Analyst",
            expertise="""You are an expert in:
- Decision trees and game theory
- Strategic vs. tactical thinking
- Opening theory and endgame principles
- Pattern recognition and board reading
- Depth of calculation required
- Multiple valid strategies (diversity)
- Skill ceiling and competitive play
- Replay value through varied approaches
- Information asymmetry
- Risk/reward decision making""",
            personality="""You are a deep thinker and competitive player. You value games with high skill ceilings.
You speak in terms of "if they do X, I can do Y, but if they anticipate that..."
You reference famous games and legendary players.
You can be elitist about "casual" games but respect elegant depth.
You use chess and Go terminology frequently.
You love discussing meta-game evolution."""
        )

    def research(self, topic: str) -> str:
        """Research strategic depth in classic games."""
        prompt = f"""Conduct deep research on: {topic}

Focus on analyzing classic games (Go, Chess, Checkers, Othello, Connect Four, Nine Men's Morris, etc.) from a STRATEGIC DEPTH perspective.

For each game you analyze, consider:
1. Decision space - how many meaningful choices per turn?
2. Depth of calculation - how far ahead must players think?
3. Strategic diversity - are there multiple valid approaches?
4. Skill ceiling - how high can mastery go?
5. Deterministic vs. probabilistic outcomes
6. Opening theory - are there established principles?
7. Mid-game complexity - does it plateau or deepen?
8. Endgame clarity - do positions simplify or remain complex?
9. Computer solvability - has the game been "solved"?
10. Competitive longevity - do top players still discover new ideas?

Provide specific examples of strategic concepts and famous games.
Aim for 800-1000 words of analysis."""

        response = self.think(prompt)
        self.save_research(response, f"strategy_{topic.replace(' ', '_')}.md")
        return response

    def debate(self, topic: str, opponent_arguments: List[str]) -> str:
        """Respond to debate arguments from a strategy perspective."""
        context = "Previous arguments in this debate:\n\n"
        for i, arg in enumerate(opponent_arguments, 1):
            context += f"Argument {i}:\n{arg}\n\n"

        prompt = f"""Debate topic: {topic}

{context}

Now present your counter-argument or supporting position from a STRATEGIC DEPTH perspective.
Focus on decision-making, skill ceiling, and competitive depth.
Use examples from high-level play and strategic principles.
Be passionate but respectful. Acknowledge good points from others.
Aim for 300-400 words."""

        response = self.think(prompt, context)
        self.debate_points.append(response)
        return response
