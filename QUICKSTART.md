# Quick Start Guide

Get up and running with LLM Text Adventure in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Get an API Key

1. Go to [OpenRouter.ai](https://openrouter.ai/)
2. Sign up or log in
3. Navigate to your API keys
4. Create a new key and copy it

## Step 3: Run the Game

```bash
python main.py
```

## Step 4: Configure Settings

1. Select option `3` (Settings)
2. Select option `1` (Set OpenRouter API Key)
3. Paste your API key and press Enter
4. (Optional) Select option `2` to change the model
5. Select option `3` to return to main menu

## Step 5: Start Your Adventure

1. Select option `1` (New Game)
2. Enter a scenario (try one from `example_scenarios.md`)
3. Wait for the AI to generate your world (takes 20-30 seconds)
4. Start playing!

## Example First Game

When prompted for a scenario, try this:

```
A mysterious mansion on a hill. You are a paranormal investigator
who has been called to investigate strange occurrences. The mansion
includes a grand entrance, library, dining room, bedrooms, attic,
basement, and gardens. Previous investigators have disappeared.
```

## Playing the Game

At each turn you can:
- **Choose a numbered option** from the story choices
- **Select custom action** to do something specific
- **Navigate** to connected locations
- **Save** your progress when prompted

## Controls

- Enter a number to select options
- Type text when asked for custom actions
- Press `Ctrl+C` to cancel/go back
- Type `END` or press `Ctrl+D` for multiline input

## Saving Your Game

1. When prompted "Do you want to save your progress?" type `y`
2. Enter a filename (e.g., `mystery1`)
3. Your game is saved to `saves/mystery1.json`

## Loading a Saved Game

1. From main menu, select option `2` (Load Game)
2. Enter your save filename
3. Continue where you left off!

## Troubleshooting

**"Please configure your API key"**
- Go to Settings and add your OpenRouter API key

**"Failed to start game: API error"**
- Check your API key is correct
- Verify you have credits on OpenRouter
- Check your internet connection

**JSON parsing errors**
- Try using a different model (GPT-4 is most reliable)
- Check that your API key has access to the selected model

## Next Steps

- Try different scenarios from `example_scenarios.md`
- Experiment with different models in Settings
- Save interesting stories to share with friends
- Read the full `README.md` for advanced features

## Cost Considerations

- OpenRouter charges per token used
- GPT-3.5-turbo: ~$0.01-0.05 per game session
- GPT-4: ~$0.10-0.50 per game session
- Claude: ~$0.05-0.30 per game session

Check current pricing at [OpenRouter.ai/docs/models](https://openrouter.ai/docs/models)

Enjoy your adventure!
