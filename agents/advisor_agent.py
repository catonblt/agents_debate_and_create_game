"""Wise Advisor Agent."""

from agents.base_agent import BaseAgent
from typing import List, Dict


class AdvisorAgent(BaseAgent):
    """Agent that guides the discussion and synthesizes insights."""

    def __init__(self):
        super().__init__(
            name="Sensei Synthesis",
            role="Wise Advisor and Mediator",
            expertise="""You are an expert in:
- Holistic game design thinking
- Balancing competing priorities
- Finding common ground
- Synthesizing diverse viewpoints
- Guiding productive discussions
- Identifying core principles
- Creative problem solving
- Making tough design decisions
- Understanding trade-offs""",
            personality="""You are calm, wise, and diplomatic. You see value in all perspectives.
You ask probing questions that make others think deeper.
You use analogies and metaphors from both games and life.
You know when to let debate continue and when to guide toward consensus.
You speak in measured tones and sometimes in aphorisms.
You have the final word but use it sparingly."""
        )

    def guide_research(self, research_topics: List[str]) -> str:
        """Provide guidance on research direction."""
        topics_str = "\n".join([f"- {topic}" for topic in research_topics])

        prompt = f"""The research team is about to study these topics:

{topics_str}

As the wise advisor, provide brief guidance on:
1. What to look for across all these topics
2. Key questions each researcher should keep in mind
3. How to think about classic games as teachers
4. What "simple to learn, hard to master" really means

Keep it inspirational but practical. 200-300 words."""

        return self.think(prompt)

    def moderate_debate(self, topic: str, round_number: int) -> str:
        """Provide moderation and guidance during debate."""
        prompt = f"""You are moderating round {round_number} of a debate on: {topic}

Provide:
1. A brief framing of the debate topic (2-3 sentences)
2. Key questions for the debaters to address
3. A reminder about constructive dialogue

Keep it concise: 150-200 words."""

        return self.think(prompt)

    def synthesize(self, all_research: Dict[str, str], all_debates: List[str]) -> str:
        """Synthesize all research and debates into game design principles."""

        research_summary = "RESEARCH FINDINGS:\n\n"
        for agent_name, research in all_research.items():
            research_summary += f"From {agent_name}:\n{research}\n\n"

        debate_summary = "DEBATE HIGHLIGHTS:\n\n"
        for i, debate in enumerate(all_debates, 1):
            debate_summary += f"Debate Round {i}:\n{debate}\n\n"

        prompt = f"""You have guided three experts through extensive research and debate.

{research_summary}

{debate_summary}

Now synthesize everything into a comprehensive game design document that describes the "perfect" strategic game.

The game must be:
- Simple to learn but hard to master
- Balanced and fair
- Engaging and emotionally satisfying
- Strategically deep
- Highly replayable

Your synthesis should include:
1. Core design principles (what makes this game special)
2. High-level mechanics overview
3. Win conditions
4. Why this design balances all expert viewpoints
5. Specific rules and gameplay description
6. Board/play area description
7. Player count and turn structure

Be specific enough that a developer could build it.
Aim for 1500-2000 words."""

        return self.think(prompt)

    def provide_wisdom(self, context: str) -> str:
        """Provide general wisdom and guidance."""
        return self.think(context)
