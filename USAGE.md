# Usage Guide

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Anthropic API Key** - Get one from https://console.anthropic.com/

## Setup

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your API key:
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

## Running the System

### Full Process (Recommended)

Run the complete multi-agent process:

```bash
python main.py
```

This will execute all phases:
1. **Research Phase** - Agents study classic games (Go, Chess, Checkers, etc.)
2. **Debate Phase** - Agents debate key game design questions
3. **Synthesis Phase** - Advisor creates the perfect game design
4. **Highlights Phase** - Generate debate highlight reel
5. **Prototype Phase** - Create HTML game prototype

**Expected Runtime:** 10-20 minutes depending on API response times

### Output Files

After completion, you'll find:

- `research/*.md` - Research papers from each agent
- `debates/*.md` - Full debate transcripts
- `debates/HIGHLIGHTS.md` - **Curated debate highlights** ⭐
- `game/game_design.md` - **Final game design document** ⭐
- `game/prototype.html` - **Playable game prototype** ⭐

## Playing the Game

1. Open `game/prototype.html` in any modern web browser
2. Read the instructions on the page
3. Play!

## Creating an Executable

To package the game as a standalone executable:

```bash
python package_game.py
```

This creates:
- `dist/game_executable.html` - Self-contained game file
- Platform-specific executable (if using PyInstaller for Python wrapper)

## Customization

### Modify Agent Personalities

Edit files in `agents/` to change how agents think and debate:
- `mechanics_agent.py` - Game rules expert
- `psychology_agent.py` - Player experience expert
- `strategy_agent.py` - Competitive depth expert
- `advisor_agent.py` - Wise mediator

### Change Debate Topics

Edit `main.py` line ~110 to modify debate questions:

```python
debate_topics = [
    "Your custom debate question here?",
    ...
]
```

### Adjust Research Focus

Modify research topics in `main.py` line ~67

## Troubleshooting

### API Key Issues
- Ensure `.env` file exists and contains valid `ANTHROPIC_API_KEY`
- Check API key permissions at https://console.anthropic.com/

### Rate Limits
- The system makes multiple API calls
- If you hit rate limits, the script will error
- Wait a few minutes and try again

### Output Quality
- Agents use Claude Sonnet 4.5 for high-quality responses
- If responses seem off, check your API key and model availability

## Cost Considerations

This system makes approximately 15-20 API calls with varying token counts:
- Research calls: ~4000 tokens each
- Debate calls: ~2000 tokens each
- Synthesis calls: ~6000 tokens each

Estimated cost per full run: $0.50 - $2.00 depending on response lengths

## Tips

1. **Read the highlights first** - `debates/HIGHLIGHTS.md` gives you the best parts
2. **Review the game design** - `game/game_design.md` before playing
3. **Run multiple times** - Different runs produce different games!
4. **Experiment with topics** - Modify debate questions for different outcomes

## Support

For issues or questions:
- Check the README.md
- Review agent system prompts in `agents/*.py`
- Ensure all dependencies are installed

## Next Steps

After getting your perfect game:
1. Play and test it thoroughly
2. Iterate on the design (re-run with different prompts)
3. Polish the HTML/CSS/JS
4. Share with others!
5. Package as executable for distribution
