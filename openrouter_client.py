import requests
import json
from typing import Optional, Dict, Any


class OpenRouterClient:
    """Client for interacting with the OpenRouter API."""

    def __init__(self, api_key: str, model: str = "openai/gpt-3.5-turbo"):
        self.api_key = api_key
        self.model = model
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"

    def generate(self, prompt: str, system_prompt: Optional[str] = None, temperature: float = 0.7) -> str:
        """
        Generate text using the OpenRouter API.

        Args:
            prompt: The user prompt to send
            system_prompt: Optional system prompt
            temperature: Sampling temperature (0-2)

        Returns:
            The generated text response
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        data = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature
        }

        try:
            response = requests.post(self.base_url, headers=headers, json=data)
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            raise Exception(f"OpenRouter API error: {str(e)}")

    def generate_location_tree(self, scenario: str) -> Dict[str, Any]:
        """
        Generate a location tree for the given scenario.

        Args:
            scenario: The story scenario

        Returns:
            Dictionary containing the location tree
        """
        system_prompt = """You are a creative game designer. Generate location trees for text adventures in valid JSON format only.
Do not include any explanation or markdown formatting - just output the raw JSON."""

        prompt = f"""Given this scenario: "{scenario}"

Generate a location tree with 8-12 interconnected locations. Output ONLY valid JSON in this exact format:

{{
  "locations": [
    {{
      "name": "Location Name",
      "description": "Brief description",
      "connections": [
        {{"name": "Connected Location", "direction": "N"}},
        {{"name": "Another Location", "direction": "S"}}
      ]
    }}
  ]
}}

Use directions: N, S, E, W, NE, NW, SE, SW, U (up), D (down).
Ensure connections are logical and bidirectional."""

        response = self.generate(prompt, system_prompt, temperature=0.8)

        # Clean up response to extract JSON
        response = response.strip()
        if response.startswith("```json"):
            response = response[7:]
        if response.startswith("```"):
            response = response[3:]
        if response.endswith("```"):
            response = response[:-3]
        response = response.strip()

        try:
            return json.loads(response)
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse location tree JSON: {str(e)}\nResponse: {response}")

    def validate_and_fix_location_tree(self, location_tree: Dict[str, Any], scenario: str) -> Dict[str, Any]:
        """
        Validate and fix any issues in the location tree.

        Args:
            location_tree: The initial location tree
            scenario: The story scenario

        Returns:
            Corrected location tree
        """
        system_prompt = """You are a game design validator. Check location trees for errors and output corrected JSON only.
Do not include any explanation or markdown formatting - just output the raw JSON."""

        prompt = f"""Review this location tree for scenario: "{scenario}"

Current tree:
{json.dumps(location_tree, indent=2)}

Check for:
1. Bidirectional consistency (if A connects to B going N, B should connect to A going S)
2. Direction logic (opposite directions should match: N<->S, E<->W, NE<->SW, NW<->SE, U<->D)
3. All referenced locations exist in the tree
4. No duplicate location names
5. Each location has at least one connection

Output ONLY the corrected JSON in the same format. If no corrections needed, output the original tree."""

        response = self.generate(prompt, system_prompt, temperature=0.3)

        # Clean up response
        response = response.strip()
        if response.startswith("```json"):
            response = response[7:]
        if response.startswith("```"):
            response = response[3:]
        if response.endswith("```"):
            response = response[:-3]
        response = response.strip()

        try:
            return json.loads(response)
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse validated location tree JSON: {str(e)}\nResponse: {response}")

    def start_story(self, scenario: str, location_tree: Dict[str, Any]) -> Dict[str, Any]:
        """
        Start a new story based on the scenario and location tree.

        Returns:
            Dictionary with 'text', 'current_location', 'choices'
        """
        system_prompt = """You are a creative storyteller for interactive fiction. Generate engaging story content with player choices.
Always output valid JSON only, no markdown or explanation."""

        prompt = f"""Start a text adventure story.

Scenario: {scenario}

Available locations:
{json.dumps(location_tree, indent=2)}

Begin the story by:
1. Placing the player in an appropriate starting location
2. Writing an engaging opening (2-3 paragraphs)
3. Ending with 2-4 meaningful choices for the player

Output ONLY valid JSON in this format:
{{
  "text": "The story text here...",
  "current_location": "Location Name",
  "choices": [
    "Choice 1 text",
    "Choice 2 text",
    "Choice 3 text"
  ]
}}"""

        response = self.generate(prompt, system_prompt, temperature=0.9)

        # Clean up response
        response = response.strip()
        if response.startswith("```json"):
            response = response[7:]
        if response.startswith("```"):
            response = response[3:]
        if response.endswith("```"):
            response = response[:-3]
        response = response.strip()

        try:
            return json.loads(response)
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse story start JSON: {str(e)}\nResponse: {response}")

    def continue_story(self, scenario: str, story_history: str, player_choice: str, current_location: str) -> Dict[str, Any]:
        """
        Continue the story based on player's choice.

        Returns:
            Dictionary with 'text' and 'choices'
        """
        system_prompt = """You are a creative storyteller for interactive fiction. Continue the story based on player choices.
Always output valid JSON only, no markdown or explanation."""

        prompt = f"""Continue this text adventure story.

Scenario: {scenario}
Current location: {current_location}

Story so far:
{story_history}

Player chose: {player_choice}

Continue the story by:
1. Responding to the player's choice (1-2 paragraphs)
2. Advancing the narrative
3. Ending with 2-4 new meaningful choices

Output ONLY valid JSON in this format:
{{
  "text": "The continuation text here...",
  "choices": [
    "Choice 1 text",
    "Choice 2 text"
  ]
}}"""

        response = self.generate(prompt, system_prompt, temperature=0.9)

        # Clean up response
        response = response.strip()
        if response.startswith("```json"):
            response = response[7:]
        if response.startswith("```"):
            response = response[3:]
        if response.endswith("```"):
            response = response[:-3]
        response = response.strip()

        try:
            return json.loads(response)
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse story continuation JSON: {str(e)}\nResponse: {response}")

    def generate_location_description(self, location_name: str, location_data: Dict[str, Any], scenario: str) -> str:
        """
        Generate a detailed description when entering a new location.

        Args:
            location_name: Name of the location
            location_data: Location data from the tree
            scenario: The story scenario

        Returns:
            Description text
        """
        system_prompt = "You are a descriptive writer for interactive fiction. Create vivid location descriptions."

        prompt = f"""Describe this location for a text adventure.

Scenario: {scenario}
Location: {location_name}
Basic description: {location_data.get('description', '')}

Write a vivid 2-3 sentence description of entering this location. Make it atmospheric and immersive."""

        return self.generate(prompt, system_prompt, temperature=0.8)

    def handle_custom_action(self, scenario: str, story_history: str, custom_action: str, current_location: str) -> Dict[str, Any]:
        """
        Handle a custom player action.

        Returns:
            Dictionary with 'text' and 'choices'
        """
        system_prompt = """You are a creative storyteller for interactive fiction. Respond to player actions creatively.
Always output valid JSON only, no markdown or explanation."""

        prompt = f"""Continue this text adventure story based on a custom player action.

Scenario: {scenario}
Current location: {current_location}

Story so far:
{story_history}

Player action: {custom_action}

Respond to the player's action by:
1. Describing what happens (1-2 paragraphs)
2. Advancing the narrative based on their action
3. Ending with 2-4 new meaningful choices

Output ONLY valid JSON in this format:
{{
  "text": "The response text here...",
  "choices": [
    "Choice 1 text",
    "Choice 2 text"
  ]
}}"""

        response = self.generate(prompt, system_prompt, temperature=0.9)

        # Clean up response
        response = response.strip()
        if response.startswith("```json"):
            response = response[7:]
        if response.startswith("```"):
            response = response[3:]
        if response.endswith("```"):
            response = response[:-3]
        response = response.strip()

        try:
            return json.loads(response)
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse custom action JSON: {str(e)}\nResponse: {response}")
