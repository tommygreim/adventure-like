import json
from typing import Dict, Any, List, Optional
from datetime import datetime


class GameState:
    """Manages the state of the text adventure game."""

    def __init__(self):
        self.scenario: str = ""
        self.location_tree: Dict[str, Any] = {"locations": []}
        self.current_location: str = ""
        self.story_history: List[str] = []
        self.visited_locations: Dict[str, str] = {}  # location_name -> description
        self.current_choices: List[str] = []
        self.characters_in_locations: Dict[str, List[str]] = {}  # location -> list of character names

    def reset(self):
        """Reset the game state."""
        self.scenario = ""
        self.location_tree = {"locations": []}
        self.current_location = ""
        self.story_history = []
        self.visited_locations = {}
        self.current_choices = []
        self.characters_in_locations = {}

    def set_scenario(self, scenario: str):
        """Set the game scenario."""
        self.scenario = scenario

    def set_location_tree(self, location_tree: Dict[str, Any]):
        """Set the location tree."""
        self.location_tree = location_tree

    def set_current_location(self, location: str):
        """Set the current location."""
        self.current_location = location

    def add_story_text(self, text: str):
        """Add text to the story history."""
        self.story_history.append(text)

    def set_choices(self, choices: List[str]):
        """Set the current available choices."""
        self.current_choices = choices

    def mark_location_visited(self, location: str, description: str):
        """Mark a location as visited with its description."""
        self.visited_locations[location] = description

    def is_location_visited(self, location: str) -> bool:
        """Check if a location has been visited."""
        return location in self.visited_locations

    def get_location_description(self, location: str) -> Optional[str]:
        """Get the cached description of a visited location."""
        return self.visited_locations.get(location)

    def get_location_data(self, location_name: str) -> Optional[Dict[str, Any]]:
        """Get location data from the tree."""
        for location in self.location_tree.get("locations", []):
            if location["name"] == location_name:
                return location
        return None

    def get_connected_locations(self, location_name: str) -> List[Dict[str, str]]:
        """Get all locations connected to the given location."""
        location_data = self.get_location_data(location_name)
        if location_data:
            return location_data.get("connections", [])
        return []

    def get_story_history_text(self) -> str:
        """Get the full story history as a single string."""
        return "\n\n".join(self.story_history)

    def to_dict(self) -> Dict[str, Any]:
        """Convert game state to a dictionary for saving."""
        return {
            "scenario": self.scenario,
            "location_tree": self.location_tree,
            "current_location": self.current_location,
            "story_history": self.story_history,
            "visited_locations": self.visited_locations,
            "current_choices": self.current_choices,
            "characters_in_locations": self.characters_in_locations,
            "saved_at": datetime.now().isoformat()
        }

    def from_dict(self, data: Dict[str, Any]):
        """Load game state from a dictionary."""
        self.scenario = data.get("scenario", "")
        self.location_tree = data.get("location_tree", {"locations": []})
        self.current_location = data.get("current_location", "")
        self.story_history = data.get("story_history", [])
        self.visited_locations = data.get("visited_locations", {})
        self.current_choices = data.get("current_choices", [])
        self.characters_in_locations = data.get("characters_in_locations", {})

    def save_to_file(self, filename: str):
        """Save the game state to a JSON file."""
        with open(filename, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)

    def load_from_file(self, filename: str):
        """Load the game state from a JSON file."""
        with open(filename, 'r') as f:
            data = json.load(f)
            self.from_dict(data)
