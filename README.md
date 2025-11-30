# LLM Text Adventure

An interactive text adventure game powered by Large Language Models via the OpenRouter API. Create unique, procedurally-generated story experiences with dynamic locations, choices, and narratives.

## Features

- **AI-Powered Story Generation**: Uses LLMs to create dynamic, responsive narratives
- **Procedural Location Trees**: Automatically generates interconnected game worlds based on your scenario
- **Multiple Interaction Modes**:
  - Choose from AI-generated story options
  - Enter custom actions via text input
  - Navigate between locations
  - Interact with environments and characters
- **Save/Load System**: Save your progress and continue later
- **Flexible Model Selection**: Use any model available on OpenRouter
- **Location Caching**: Visited locations are remembered for consistency

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd adventure-like
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Get an OpenRouter API key:
   - Sign up at [OpenRouter](https://openrouter.ai/)
   - Get your API key from the dashboard

## Usage

Run the game:
```bash
python main.py
```

### First Time Setup

1. Select **Settings** from the main menu
2. Enter your OpenRouter API key
3. (Optional) Choose a different model (default is `openai/gpt-3.5-turbo`)

### Starting a New Game

1. Select **New Game** from the main menu
2. Enter your story scenario. For example:
   ```
   A mystery at a beachside hotel where guests are disappearing.
   The player is a detective who just arrived.
   ```
3. Wait while the AI:
   - Generates a location tree for your scenario
   - Validates the connections
   - Creates the opening scene
4. Start playing!

### During Gameplay

You'll be presented with several options at each turn:

1. **Story Choices**: Select from AI-generated narrative options
2. **Custom Action**: Enter your own action in free text
3. **Navigation**: Move to connected locations
   - First-time visits generate new descriptions
   - Returning to locations shows cached descriptions

When in a location, you can:
- Navigate to adjacent areas
- Interact with the environment
- Return to the main story

### Saving and Loading

- You'll be prompted to save after each turn
- Save files are stored in the `saves/` directory as JSON
- Load games from the main menu

## Game Flow

### 1. Location Tree Generation

The AI creates a coherent world map with:
- 8-12 interconnected locations
- Directional connections (N, S, E, W, NE, NW, SE, SW, U, D)
- Location descriptions
- Logical adjacency

### 2. Story Generation

The AI:
- Places you in an appropriate starting location
- Generates narrative text based on your choices
- Provides 2-4 meaningful choices at each decision point
- Maintains consistency with the scenario and location tree

### 3. Navigation

- Move between connected locations
- First visits trigger detailed descriptions
- Subsequent visits show cached descriptions
- All navigation respects the location tree structure

## Configuration

### Models

You can use any OpenRouter-compatible model. Popular choices:

- `openai/gpt-3.5-turbo` - Fast and economical
- `openai/gpt-4` - High quality, slower
- `anthropic/claude-3-sonnet` - Great for creative writing
- `anthropic/claude-3-opus` - Highest quality
- `google/gemini-pro` - Good balance
- `x-ai/grok-beta` - Grok 2, fast and creative
- `x-ai/grok-vision-beta` - Grok 2 with vision capabilities
- `x-ai/grok-4.1-fast:free` - Grok 4 Fast (free tier)

### File Structure

```
adventure-like/
├── main.py                 # Main game controller
├── openrouter_client.py    # OpenRouter API client
├── game_state.py          # Game state management
├── config.py              # Configuration handling
├── ui.py                  # User interface
├── requirements.txt       # Python dependencies
├── config.json           # Your API key and settings (auto-generated)
└── saves/                # Saved games directory
```

## Save File Format

Save files are JSON and include:
- Scenario text
- Complete location tree
- Current location
- Full story history
- Visited locations with descriptions
- Current choices
- Timestamp

You can manually edit save files if needed, or share them with others.

## Tips for Better Games

1. **Scenario Writing**: Be specific but not overly restrictive
   - Good: "A cyberpunk noir detective story in a rainy megacity"
   - Too vague: "An adventure"
   - Too specific: "Exactly this plot happens..."

2. **Model Selection**:
   - Use GPT-3.5 for quick testing and iteration
   - Use GPT-4 or Claude for highest quality narratives
   - More expensive models produce more creative and coherent stories

3. **Custom Actions**:
   - Be specific about what you want to do
   - The AI will interpret and respond creatively
   - You can interact with any element mentioned in the story

4. **Save Often**: The AI generates unique content each time, so save when you get an interesting development

## Troubleshooting

### "API Error" Messages
- Check your API key is correct
- Verify you have credits on your OpenRouter account
- Check your internet connection

### Malformed JSON Responses
- Some models work better than others
- Try a different model (GPT-4 or Claude are most reliable)
- Restart the generation process

### Location Tree Issues
- The validation step should catch most problems
- If navigation seems broken, check the save file
- You can manually edit the location tree in the save file

## License

MIT License - feel free to modify and distribute

## Contributing

Contributions welcome! Areas for improvement:
- Additional interaction modes
- Character memory system
- Inventory management
- Combat system
- Puzzle mechanics
- Multi-player support
