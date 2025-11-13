# 🎮 AI Agents Debate & Create Game

A groundbreaking multi-agent system where specialized AI agents research classic games, engage in structured debates, and collaboratively design the "perfect" strategic game.

## 🌟 Overview

This project demonstrates advanced AI collaboration by creating a system where four distinct AI agents work together:

1. **Dr. Rulius Mechanos** (Game Mechanics Specialist) - Analyzes rules, balance, and elegant design
2. **Dr. Maya Mindgame** (Player Psychology Expert) - Studies engagement and emotional experience
3. **Grandmaster Tacticus** (Strategic Depth Analyst) - Evaluates competitive depth and mastery
4. **Sensei Synthesis** (Wise Advisor) - Guides discussion and synthesizes insights

These agents conduct independent research on classic games (Go, Chess, Checkers, etc.), engage in structured debates about game design principles, and ultimately create a novel game that balances all their perspectives.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Anthropic API key ([Get one here](https://console.anthropic.com/))

### Installation

```bash
# 1. Clone the repository
git clone <repository-url>
cd agents_debate_and_create_game

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up your API key
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### Run the System

```bash
python main.py
```

**Runtime:** 10-20 minutes (multiple AI agents making API calls)

**Output:**
- Research papers in `research/`
- Debate transcripts in `debates/`
- **Debate highlights in `debates/HIGHLIGHTS.md`** ⭐
- **Final game design in `game/game_design.md`** ⭐
- **Playable prototype in `game/prototype.html`** ⭐

### Play the Game

```bash
# Simply open the prototype in a browser
open game/prototype.html
```

## 📁 Project Structure

```
agents_debate_and_create_game/
├── agents/                    # AI agent implementations
│   ├── base_agent.py         # Base agent class
│   ├── mechanics_agent.py    # Game mechanics specialist
│   ├── psychology_agent.py   # Player psychology expert
│   ├── strategy_agent.py     # Strategic depth analyst
│   └── advisor_agent.py      # Wise advisor/mediator
├── research/                  # Generated research papers
├── debates/                   # Debate transcripts
│   └── HIGHLIGHTS.md         # Curated debate highlights
├── game/                      # Final game output
│   ├── game_design.md        # Complete design document
│   └── prototype.html        # Playable HTML game
├── dist/                      # Packaged distributions
├── main.py                    # Main orchestrator
├── package_game.py           # Game packaging tool
├── requirements.txt          # Python dependencies
├── USAGE.md                  # Detailed usage guide
└── README.md                 # This file
```

## 🎯 How It Works

### Phase 1: Research
Each agent independently researches classic games from their perspective:
- **Mechanics Agent**: Analyzes rule systems, balance, and elegance
- **Psychology Agent**: Studies player engagement and emotional arcs
- **Strategy Agent**: Evaluates decision trees and competitive depth

### Phase 2: Debates
Agents engage in structured debates on key questions:
- "What is more important: simple rules or strategic depth?"
- "Should games favor first player or allow comebacks?"
- "One optimal strategy or multiple viable approaches?"
- "What role should randomness play?"

### Phase 3: Synthesis
The Advisor agent synthesizes all research and debates into a comprehensive game design that balances all perspectives.

### Phase 4: Highlights
A curated "highlight reel" of the best debate moments is generated.

### Phase 5: Prototype
A fully functional HTML/CSS/JavaScript prototype is created based on the design.

## 🎲 The Perfect Game

The system designs a game that is:
- ✅ **Simple to learn** - Clear rules, quick to understand
- ✅ **Hard to master** - Deep strategic complexity
- ✅ **Balanced** - Fair for all players
- ✅ **Engaging** - Emotionally satisfying
- ✅ **Replayable** - Multiple valid strategies

Each run produces a different game based on the AI agents' discussions!

## 📦 Packaging & Distribution

Package your game for distribution:

```bash
python package_game.py
```

This creates:
- Standalone HTML file (no dependencies)
- Python launcher script
- Instructions for creating executables (PyInstaller, Electron)

See `USAGE.md` for detailed packaging instructions.

## 🔧 Customization

### Modify Agent Personalities
Edit files in `agents/` to change how agents think and debate.

### Change Debate Topics
Edit `main.py` around line 110 to modify debate questions.

### Adjust Research Focus
Modify research topics in `main.py` around line 67.

## 💡 Example Output

After running `main.py`, you'll get:

1. **Research Papers** - Deep analysis of classic games from three perspectives
2. **Debate Transcripts** - Full arguments and counter-arguments
3. **Highlight Reel** - Best moments from debates (read this first!)
4. **Game Design Doc** - Complete specification of the perfect game
5. **Playable Prototype** - Working HTML game you can play immediately

## 💰 Cost Considerations

- Uses Claude Sonnet 4.5 (high-quality responses)
- Approximately 15-20 API calls per full run
- Estimated cost: **$0.50 - $2.00** per complete session

## 🎓 Use Cases

- **AI Research**: Study multi-agent collaboration and debate
- **Game Design**: Generate novel game concepts
- **Education**: Teach game design principles
- **Entertainment**: Create unique games for fun
- **Prototyping**: Rapidly iterate on game ideas

## 🤝 Contributing

This project demonstrates:
- Multi-agent AI systems
- Structured debate frameworks
- AI-assisted creative design
- Automated prototype generation

Feel free to:
- Modify agent personalities
- Add new debate topics
- Improve the prototype generation
- Create new game genres

## 📄 License

MIT License - Feel free to use and modify!

## 🆘 Troubleshooting

**API Key Issues**: Ensure `.env` file exists with valid `ANTHROPIC_API_KEY`

**Rate Limits**: If you hit API rate limits, wait a few minutes and retry

**No Output**: Check that you have internet connection and valid API access

## 📚 Learn More

- See `USAGE.md` for detailed usage instructions
- Check `agents/*.py` to understand agent thinking
- Read generated `debates/HIGHLIGHTS.md` for debate insights
- Review `game/game_design.md` to see the synthesis process

## 🎉 Have Fun!

This system creates genuinely novel games through AI collaboration. Each run is unique. Try running it multiple times with different configurations to see what emerges!

---

*Built with Claude Sonnet 4.5 and powered by multi-agent AI collaboration*
