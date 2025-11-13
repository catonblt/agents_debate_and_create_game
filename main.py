#!/usr/bin/env python3
"""
Main orchestrator for the multi-agent game design system.

This script coordinates:
1. Research phase - agents study classic games
2. Debate phase - agents discuss their findings
3. Synthesis phase - advisor creates the perfect game design
4. Prototype phase - HTML implementation
"""

import os
import json
from datetime import datetime
from typing import List, Dict
from dotenv import load_dotenv

from agents.mechanics_agent import MechanicsAgent
from agents.psychology_agent import PsychologyAgent
from agents.strategy_agent import StrategyAgent
from agents.advisor_agent import AdvisorAgent


class GameDesignOrchestrator:
    """Orchestrates the multi-agent game design process."""

    def __init__(self):
        load_dotenv()
        self.mechanics_agent = MechanicsAgent()
        self.psychology_agent = PsychologyAgent()
        self.strategy_agent = StrategyAgent()
        self.advisor = AdvisorAgent()
        self.all_agents = [self.mechanics_agent, self.psychology_agent, self.strategy_agent]

        # Ensure output directories exist
        os.makedirs("research", exist_ok=True)
        os.makedirs("debates", exist_ok=True)
        os.makedirs("game", exist_ok=True)

        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    def log(self, message: str, prefix: str = "INFO"):
        """Log a message with timestamp."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] {prefix}: {message}")

    def phase_1_research(self):
        """Phase 1: Each agent conducts research on classic games."""
        self.log("=" * 80, "")
        self.log("PHASE 1: RESEARCH", "START")
        self.log("=" * 80, "")

        # Advisor provides initial guidance
        self.log("Advisor providing research guidance...", "")
        research_topics = [
            "Core mechanics and rule elegance in classic games",
            "Player psychology and engagement patterns",
            "Strategic depth and competitive play"
        ]
        guidance = self.advisor.guide_research(research_topics)
        self.log(f"\nAdvisor's Guidance:\n{guidance}\n", "")

        # Save guidance
        with open(f"research/00_advisor_guidance.md", 'w') as f:
            f.write(f"# Research Guidance from {self.advisor.name}\n\n")
            f.write(guidance)

        # Each agent conducts research
        research_topics_detailed = [
            ("Core game mechanics across classic games", self.mechanics_agent),
            ("Player psychology in classic strategic games", self.psychology_agent),
            ("Strategic depth and mastery in traditional games", self.strategy_agent)
        ]

        for topic, agent in research_topics_detailed:
            self.log(f"{agent.name} researching: {topic}", "")
            research = agent.research(topic)
            self.log(f"  ✓ Research complete ({len(research)} chars)", "")

        self.log("=" * 80, "")
        self.log("PHASE 1 COMPLETE: All research files saved to research/", "DONE")
        self.log("=" * 80, "")

    def phase_2_debates(self):
        """Phase 2: Agents debate key game design questions."""
        self.log("=" * 80, "")
        self.log("PHASE 2: DEBATES", "START")
        self.log("=" * 80, "")

        debate_topics = [
            "What is more important: simple rules or strategic depth?",
            "Should the perfect game favor the first player, be perfectly balanced, or allow comeback mechanics?",
            "Is it better to have one optimal strategy or multiple viable approaches?",
            "What role should luck or randomness play in a strategic game?"
        ]

        all_debate_transcripts = []

        for round_num, topic in enumerate(debate_topics, 1):
            self.log(f"\n{'='*60}", "")
            self.log(f"DEBATE ROUND {round_num}: {topic}", "")
            self.log(f"{'='*60}", "")

            # Advisor introduces the topic
            moderation = self.advisor.moderate_debate(topic, round_num)
            self.log(f"\n{self.advisor.name}:\n{moderation}\n", "")

            debate_transcript = f"# Debate Round {round_num}: {topic}\n\n"
            debate_transcript += f"## Moderator Introduction\n\n{moderation}\n\n"
            debate_transcript += f"## Arguments\n\n"

            # Each agent presents arguments (they can see each other's arguments)
            arguments = []

            for agent in self.all_agents:
                self.log(f"{agent.name} is formulating their argument...", "")
                argument = agent.debate(topic, arguments)
                arguments.append(argument)

                self.log(f"\n{agent.name}:\n{argument}\n", "")
                debate_transcript += f"### {agent.name} - {agent.role}\n\n{argument}\n\n"

            # Save debate transcript
            filename = f"debates/round_{round_num}_{topic[:30].replace(' ', '_').replace('?', '').replace(':', '')}.md"
            with open(filename, 'w') as f:
                f.write(debate_transcript)

            all_debate_transcripts.append(debate_transcript)

        self.log("=" * 80, "")
        self.log("PHASE 2 COMPLETE: All debates saved to debates/", "DONE")
        self.log("=" * 80, "")

        return all_debate_transcripts

    def phase_3_synthesis(self, debate_transcripts: List[str]):
        """Phase 3: Advisor synthesizes research and debates into game design."""
        self.log("=" * 80, "")
        self.log("PHASE 3: SYNTHESIS", "START")
        self.log("=" * 80, "")

        # Gather all research
        all_research = {}
        for agent in self.all_agents:
            if agent.research_notes:
                all_research[agent.name] = "\n\n".join(agent.research_notes)

        self.log("Advisor synthesizing all findings into the perfect game design...", "")
        game_design = self.advisor.synthesize(all_research, debate_transcripts)

        self.log(f"\n{'='*60}", "")
        self.log("THE PERFECT GAME DESIGN", "")
        self.log(f"{'='*60}", "")
        self.log(f"\n{game_design}\n", "")

        # Save the game design
        with open(f"game/game_design.md", 'w') as f:
            f.write(f"# The Perfect Strategic Game\n\n")
            f.write(f"*Synthesized by {self.advisor.name}*\n\n")
            f.write(f"*Session: {self.session_id}*\n\n")
            f.write(game_design)

        self.log("=" * 80, "")
        self.log("PHASE 3 COMPLETE: Game design saved to game/game_design.md", "DONE")
        self.log("=" * 80, "")

        return game_design

    def phase_4_highlights(self, debate_transcripts: List[str]):
        """Phase 4: Create debate highlight reel."""
        self.log("=" * 80, "")
        self.log("PHASE 4: CREATING DEBATE HIGHLIGHTS", "START")
        self.log("=" * 80, "")

        # Advisor creates highlights
        prompt = f"""Review these debate transcripts and create an exciting "highlight reel" in markdown format.

{"".join(debate_transcripts)}

Create a highlights document that includes:
1. Opening summary - what were the key tensions and agreements?
2. Best arguments - quote the most compelling points from each expert
3. Heated moments - where did they strongly disagree?
4. Breakthrough insights - what novel ideas emerged?
5. Consensus points - what did they all agree on?
6. Final synthesis - how did these debates shape the final game design?

Make it engaging and narrative. Use quotes. Show the evolution of ideas.
Aim for 1000-1500 words."""

        self.log("Advisor creating highlight reel...", "")
        highlights = self.advisor.provide_wisdom(prompt)

        with open(f"debates/HIGHLIGHTS.md", 'w') as f:
            f.write(f"# Debate Highlights: The Quest for the Perfect Game\n\n")
            f.write(f"*Curated by {self.advisor.name}*\n\n")
            f.write(highlights)

        self.log("=" * 80, "")
        self.log("PHASE 4 COMPLETE: Highlights saved to debates/HIGHLIGHTS.md", "DONE")
        self.log("=" * 80, "")

    def generate_game_prototype(self, game_design: str):
        """Phase 5: Generate HTML prototype from game design."""
        self.log("=" * 80, "")
        self.log("PHASE 5: GENERATING PROTOTYPE", "START")
        self.log("=" * 80, "")

        prompt = f"""Based on this game design, create a fully functional HTML/CSS/JavaScript prototype.

GAME DESIGN:
{game_design}

Create a single-file HTML page that includes:
1. Complete implementation of the game logic
2. Visual board/play area with CSS styling
3. Player turn management
4. Win condition detection
5. Move validation
6. Score/status display
7. Reset/new game button
8. Clear instructions for players
9. Responsive design that works on desktop

Requirements:
- All code in ONE file (HTML with inline CSS and JavaScript)
- No external dependencies
- Clean, modern UI
- Fully playable
- Well-commented code

Provide the complete HTML file content."""

        self.log("Advisor designing the prototype...", "")
        html_content = self.advisor.provide_wisdom(prompt)

        # Extract just the HTML if there's explanation around it
        if "```html" in html_content:
            html_content = html_content.split("```html")[1].split("```")[0].strip()
        elif "```" in html_content:
            html_content = html_content.split("```")[1].split("```")[0].strip()

        with open("game/prototype.html", 'w') as f:
            f.write(html_content)

        self.log("=" * 80, "")
        self.log("PHASE 5 COMPLETE: Prototype saved to game/prototype.html", "DONE")
        self.log("=" * 80, "")

    def run_full_process(self):
        """Run the complete process from research to prototype."""
        self.log("🎮 MULTI-AGENT GAME DESIGN SYSTEM", "START")
        self.log(f"Session ID: {self.session_id}", "")
        self.log("", "")

        try:
            # Phase 1: Research
            self.phase_1_research()

            # Phase 2: Debates
            debate_transcripts = self.phase_2_debates()

            # Phase 3: Synthesis
            game_design = self.phase_3_synthesis(debate_transcripts)

            # Phase 4: Highlights
            self.phase_4_highlights(debate_transcripts)

            # Phase 5: Prototype
            self.generate_game_prototype(game_design)

            self.log("", "")
            self.log("🎉 ALL PHASES COMPLETE!", "SUCCESS")
            self.log("", "")
            self.log("Generated files:", "")
            self.log("  - research/*.md (agent research)", "")
            self.log("  - debates/*.md (debate transcripts)", "")
            self.log("  - debates/HIGHLIGHTS.md (debate highlights)", "")
            self.log("  - game/game_design.md (final design)", "")
            self.log("  - game/prototype.html (playable prototype)", "")

        except Exception as e:
            self.log(f"Error occurred: {str(e)}", "ERROR")
            raise


def main():
    """Main entry point."""
    orchestrator = GameDesignOrchestrator()
    orchestrator.run_full_process()


if __name__ == "__main__":
    main()
