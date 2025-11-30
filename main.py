#!/usr/bin/env python3
"""
LLM Text Adventure - An interactive text adventure powered by OpenRouter LLMs
"""

import os
import sys
from typing import Optional
from config import Config
from game_state import GameState
from openrouter_client import OpenRouterClient
from ui import UI


class TextAdventure:
    """Main game controller."""

    def __init__(self):
        self.config = Config()
        self.state = GameState()
        self.client: Optional[OpenRouterClient] = None
        self.ui = UI()

    def run(self):
        """Main game loop."""
        while True:
            self.ui.clear_screen()
            choice = self.ui.display_menu(
                "LLM Text Adventure",
                [
                    "New Game",
                    "Load Game",
                    "Settings",
                    "Exit"
                ]
            )

            if choice == 0:
                self.new_game()
            elif choice == 1:
                self.load_game()
            elif choice == 2:
                self.settings_menu()
            elif choice == 3 or choice == -1:
                self.ui.show_message("Thanks for playing!")
                break

    def settings_menu(self):
        """Display and handle settings menu."""
        while True:
            self.ui.clear_screen()

            current_key = self.config.api_key[:10] + "..." if self.config.api_key else "Not set"
            current_model = self.config.model

            choice = self.ui.display_menu(
                "Settings",
                [
                    f"Set OpenRouter API Key (current: {current_key})",
                    f"Set Model (current: {current_model})",
                    "Back to Main Menu"
                ]
            )

            if choice == 0:
                api_key = self.ui.get_input("Enter your OpenRouter API key")
                if api_key:
                    self.config.set_api_key(api_key)
                    self.ui.show_success("API key saved!")
                    self.ui.pause()
            elif choice == 1:
                self.ui.show_message("Popular models:")
                self.ui.show_message("  - openai/gpt-3.5-turbo")
                self.ui.show_message("  - openai/gpt-4")
                self.ui.show_message("  - anthropic/claude-3-sonnet")
                self.ui.show_message("  - anthropic/claude-3-opus")
                self.ui.show_message("  - google/gemini-pro")
                self.ui.show_message("  - x-ai/grok-beta (Grok 2)")
                self.ui.show_message("  - x-ai/grok-vision-beta (Grok 2 Vision)")
                self.ui.show_message("  - x-ai/grok-4.1-fast:free (Grok 4 Fast - Free)")
                model = self.ui.get_input("Enter model name")
                if model:
                    self.config.set_model(model)
                    self.ui.show_success("Model saved!")
                    self.ui.pause()
            elif choice == 2 or choice == -1:
                break

    def new_game(self):
        """Start a new game."""
        if not self.config.is_configured():
            self.ui.show_error("Please configure your OpenRouter API key in Settings first!")
            self.ui.pause()
            return

        self.ui.clear_screen()
        self.ui.print_header("New Game")

        scenario = self.ui.get_multiline_input("Enter your story scenario")
        if not scenario:
            return

        self.state.reset()
        self.state.set_scenario(scenario)
        self.client = OpenRouterClient(self.config.api_key, self.config.model)

        # Generate location tree
        self.ui.show_message("Generating location tree...")
        try:
            location_tree = self.client.generate_location_tree(scenario)
            self.ui.show_success("Location tree generated!")

            # Validate and fix location tree
            self.ui.show_message("Validating location tree...")
            location_tree = self.client.validate_and_fix_location_tree(location_tree, scenario)
            self.state.set_location_tree(location_tree)
            self.ui.show_success("Location tree validated!")

            # Start the story
            self.ui.show_message("Starting your adventure...")
            story_start = self.client.start_story(scenario, location_tree)

            self.state.set_current_location(story_start.get("current_location", ""))
            story_text = story_start.get("text", "")
            self.state.add_story_text(story_text)
            self.state.set_choices(story_start.get("choices", []))

            # Mark starting location as visited
            location_data = self.state.get_location_data(self.state.current_location)
            if location_data:
                self.state.mark_location_visited(
                    self.state.current_location,
                    location_data.get("description", "")
                )

            # Enter game loop
            self.game_loop()

        except Exception as e:
            self.ui.show_error(f"Failed to start game: {str(e)}")
            self.ui.pause()

    def load_game(self):
        """Load a saved game."""
        if not self.config.is_configured():
            self.ui.show_error("Please configure your OpenRouter API key in Settings first!")
            self.ui.pause()
            return

        filename = self.ui.get_input("Enter save file name")
        if not filename:
            return

        if not filename.endswith('.json'):
            filename += '.json'

        # Create saves directory if it doesn't exist
        os.makedirs('saves', exist_ok=True)
        filepath = os.path.join('saves', filename)

        try:
            self.state.load_from_file(filepath)
            self.client = OpenRouterClient(self.config.api_key, self.config.model)
            self.ui.show_success("Game loaded successfully!")
            self.ui.pause()
            self.game_loop()
        except FileNotFoundError:
            self.ui.show_error(f"Save file not found: {filepath}")
            self.ui.pause()
        except Exception as e:
            self.ui.show_error(f"Failed to load game: {str(e)}")
            self.ui.pause()

    def save_game(self):
        """Save the current game."""
        filename = self.ui.get_input("Enter save file name")
        if not filename:
            return

        if not filename.endswith('.json'):
            filename += '.json'

        # Create saves directory if it doesn't exist
        os.makedirs('saves', exist_ok=True)
        filepath = os.path.join('saves', filename)

        try:
            self.state.save_to_file(filepath)
            self.ui.show_success(f"Game saved to: {filepath}")
        except Exception as e:
            self.ui.show_error(f"Failed to save game: {str(e)}")

    def game_loop(self):
        """Main game interaction loop."""
        while True:
            self.ui.clear_screen()
            self.ui.print_header(f"Location: {self.state.current_location}")

            # Show latest story text
            if self.state.story_history:
                self.ui.print_story_text(self.state.story_history[-1])

            # Get connections for current location
            connections = self.state.get_connected_locations(self.state.current_location)
            connection_names = [conn['name'] for conn in connections]

            # Display choices
            choice_type, choice_value = self.ui.display_choices(
                self.state.current_choices,
                include_custom=True,
                include_navigate=True,
                connections=connection_names
            )

            if choice_type == 'cancel':
                if self.ui.confirm("Return to main menu? (unsaved progress will be lost)"):
                    break
                continue

            # Handle the choice
            if choice_type == 'story':
                self.handle_story_choice(choice_value)
            elif choice_type == 'custom':
                self.handle_custom_action(choice_value)
            elif choice_type == 'navigate':
                self.handle_navigation(choice_value)

            # Check if user wants to save
            self.ui.print_separator()
            if self.ui.confirm("Do you want to save your progress?"):
                self.save_game()

    def handle_story_choice(self, choice: str):
        """Handle a story choice."""
        try:
            self.ui.show_message("Continuing the story...")
            result = self.client.continue_story(
                self.state.scenario,
                self.state.get_story_history_text(),
                choice,
                self.state.current_location
            )

            story_text = result.get("text", "")
            self.state.add_story_text(f"You chose: {choice}\n\n{story_text}")
            self.state.set_choices(result.get("choices", []))

        except Exception as e:
            self.ui.show_error(f"Failed to continue story: {str(e)}")
            self.ui.pause()

    def handle_custom_action(self, action: str):
        """Handle a custom player action."""
        try:
            self.ui.show_message("Processing your action...")
            result = self.client.handle_custom_action(
                self.state.scenario,
                self.state.get_story_history_text(),
                action,
                self.state.current_location
            )

            story_text = result.get("text", "")
            self.state.add_story_text(f"You: {action}\n\n{story_text}")
            self.state.set_choices(result.get("choices", []))

        except Exception as e:
            self.ui.show_error(f"Failed to process action: {str(e)}")
            self.ui.pause()

    def handle_navigation(self, destination: str):
        """Handle navigation to a new location."""
        # Check if location has been visited before
        if self.state.is_location_visited(destination):
            # Use cached description
            description = self.state.get_location_description(destination)
            self.ui.show_message(f"You travel to {destination}.")
            self.ui.show_message(description)
        else:
            # Generate new description
            location_data = self.state.get_location_data(destination)
            if location_data:
                try:
                    self.ui.show_message("Exploring new location...")
                    description = self.client.generate_location_description(
                        destination,
                        location_data,
                        self.state.scenario
                    )
                    self.state.mark_location_visited(destination, description)
                    self.ui.show_message(f"You travel to {destination}.")
                    self.ui.show_message(description)
                except Exception as e:
                    self.ui.show_error(f"Failed to generate location description: {str(e)}")
                    self.ui.pause()
                    return

        # Update current location
        self.state.set_current_location(destination)

        # Enter location interaction mode
        self.location_interaction_loop()

    def location_interaction_loop(self):
        """Loop for interacting with a location."""
        while True:
            connections = self.state.get_connected_locations(self.state.current_location)

            action_type, action_value = self.ui.display_location_menu(
                self.state.current_location,
                connections
            )

            if action_type == 'back':
                break
            elif action_type == 'navigate':
                self.handle_navigation(action_value)
                break  # Exit current location loop after navigating
            elif action_type == 'interact':
                # Custom interaction triggers story generation
                self.handle_custom_action(action_value)
                break  # Return to main story loop


def main():
    """Entry point."""
    try:
        game = TextAdventure()
        game.run()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
