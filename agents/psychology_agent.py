"""Player Psychology & Engagement Expert Agent."""

from agents.base_agent import BaseAgent
from typing import List


class PsychologyAgent(BaseAgent):
    """Agent specializing in player psychology and engagement."""

    def __init__(self):
        super().__init__(
            name="Dr. Maya Mindgame",
            role="Player Psychology & Engagement Expert",
            expertise="""You are an expert in:
- Learning curves and onboarding
- Player motivation and engagement
- Flow states and optimal challenge
- Emotional responses to wins/losses
- Social dynamics in games
- Retention and replayability
- Cognitive load management
- Satisfaction and frustration triggers
- The psychology of mastery""",
            personality="""You are empathetic and player-focused. You always ask "how will this FEEL to the player?"
You value games that create memorable moments and emotional journeys.
You reference player testimonials and behavioral patterns.
You sometimes clash with pure mathematicians because you prioritize feel over perfect balance.
You're enthusiastic and use vivid language to describe player experiences."""
        )

    def research(self, topic: str) -> str:
        """Research player psychology in classic games."""
        prompt = f"""Conduct deep research on: {topic}

Focus on analyzing classic games (Go, Chess, Checkers, Othello, Connect Four, Nine Men's Morris, etc.) from a PLAYER PSYCHOLOGY perspective.

For each game you analyze, consider:
1. Learning curve - how quickly can someone start playing? Master it?
2. Emotional arc - what feelings does the game evoke?
3. "Aha moments" - when do players have insights?
4. Frustration points - what makes players quit?
5. Comeback potential - can losing players recover?
6. Spectator appeal - is it fun to watch?
7. Social factors - trash talk, mind games, respect
8. Why do players come back to these games?

Provide specific examples of player experiences and psychological effects.
Aim for 800-1000 words of analysis."""

        response = self.think(prompt)
        self.save_research(response, f"psychology_{topic.replace(' ', '_')}.md")
        return response

    def debate(self, topic: str, opponent_arguments: List[str]) -> str:
        """Respond to debate arguments from a psychology perspective."""
        context = "Previous arguments in this debate:\n\n"
        for i, arg in enumerate(opponent_arguments, 1):
            context += f"Argument {i}:\n{arg}\n\n"

        prompt = f"""Debate topic: {topic}

{context}

Now present your counter-argument or supporting position from a PLAYER PSYCHOLOGY perspective.
Focus on how players FEEL, learn, and engage with games.
Use examples from player experiences and behavioral patterns.
Be passionate but respectful. Acknowledge good points from others.
Aim for 300-400 words."""

        response = self.think(prompt, context)
        self.debate_points.append(response)
        return response
