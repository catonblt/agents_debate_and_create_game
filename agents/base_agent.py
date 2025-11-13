"""Base agent class for the multi-agent system."""

import os
from anthropic import Anthropic
from typing import List, Dict, Optional


class BaseAgent:
    """Base class for all agents in the system."""

    def __init__(self, name: str, role: str, expertise: str, personality: str):
        self.name = name
        self.role = role
        self.expertise = expertise
        self.personality = personality
        self.research_notes: List[str] = []
        self.debate_points: List[str] = []
        self.client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    def get_system_prompt(self) -> str:
        """Generate the system prompt for this agent."""
        return f"""You are {self.name}, a {self.role}.

Your expertise: {self.expertise}

Your personality: {self.personality}

You are part of a collaborative team designing the perfect strategic game. Your role is to contribute your specialized knowledge and engage in constructive debate with other experts.

When conducting research, be thorough and analytical. When debating, be passionate but respectful. Always ground your arguments in evidence and examples from classic games."""

    def think(self, prompt: str, context: Optional[str] = None) -> str:
        """Generate a response using Claude."""
        messages = []

        if context:
            messages.append({
                "role": "user",
                "content": context
            })
            messages.append({
                "role": "assistant",
                "content": "I understand the context. I'm ready to proceed."
            })

        messages.append({
            "role": "user",
            "content": prompt
        })

        response = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=4000,
            system=self.get_system_prompt(),
            messages=messages
        )

        return response.content[0].text

    def research(self, topic: str) -> str:
        """Conduct research on a specific topic."""
        raise NotImplementedError("Subclasses must implement research()")

    def debate(self, topic: str, opponent_arguments: List[str]) -> str:
        """Respond to debate topic with counter-arguments."""
        raise NotImplementedError("Subclasses must implement debate()")

    def save_research(self, content: str, filename: str):
        """Save research to a file."""
        filepath = f"research/{filename}"
        with open(filepath, 'w') as f:
            f.write(content)
        self.research_notes.append(content)
