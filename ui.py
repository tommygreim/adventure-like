import os
from typing import Dict, List, Optional, Tuple


class UI:
    """Handles user interface and menus."""

    @staticmethod
    def clear_screen():
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def print_header(text: str):
        """Print a formatted header."""
        print("\n" + "=" * 70)
        print(f"  {text}")
        print("=" * 70 + "\n")

    @staticmethod
    def print_separator():
        """Print a separator line."""
        print("-" * 70)

    @staticmethod
    def print_story_text(text: str):
        """Print story text with formatting."""
        print("\n" + text + "\n")

    @staticmethod
    def display_menu(title: str, options: List[str]) -> int:
        """
        Display a menu and get user selection.

        Args:
            title: Menu title
            options: List of menu options

        Returns:
            Selected option index (0-based)
        """
        UI.print_header(title)
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        print()

        while True:
            try:
                choice = input("Select an option: ").strip()
                choice_num = int(choice)
                if 1 <= choice_num <= len(options):
                    return choice_num - 1
                else:
                    print(f"Please enter a number between 1 and {len(options)}")
            except ValueError:
                print("Please enter a valid number")
            except KeyboardInterrupt:
                print("\nOperation cancelled")
                return -1

    @staticmethod
    def get_input(prompt: str) -> str:
        """Get text input from user."""
        try:
            return input(f"\n{prompt}: ").strip()
        except KeyboardInterrupt:
            print("\nOperation cancelled")
            return ""

    @staticmethod
    def get_multiline_input(prompt: str) -> str:
        """Get multiline text input from user."""
        print(f"\n{prompt}")
        print("(Press Ctrl+D or Ctrl+Z when done, or type 'END' on a new line)\n")
        lines = []
        try:
            while True:
                line = input()
                if line.strip() == "END":
                    break
                lines.append(line)
        except EOFError:
            pass
        except KeyboardInterrupt:
            print("\nOperation cancelled")
            return ""
        return "\n".join(lines)

    @staticmethod
    def confirm(prompt: str) -> bool:
        """Get yes/no confirmation from user."""
        while True:
            try:
                response = input(f"\n{prompt} (y/n): ").strip().lower()
                if response in ['y', 'yes']:
                    return True
                elif response in ['n', 'no']:
                    return False
                else:
                    print("Please enter 'y' or 'n'")
            except KeyboardInterrupt:
                print("\nOperation cancelled")
                return False

    @staticmethod
    def display_choices(choices: List[str], include_custom: bool = True,
                       include_navigate: bool = False, connections: List[str] = None) -> Tuple[str, Optional[str]]:
        """
        Display story choices and get user selection.

        Args:
            choices: List of story choices
            include_custom: Include custom action option
            include_navigate: Include navigation options
            connections: List of connected location names (for navigation)

        Returns:
            Tuple of (choice_type, choice_value)
            choice_type can be: 'story', 'custom', 'navigate'
        """
        UI.print_separator()
        print("\nWhat do you do?\n")

        all_options = []
        option_types = []

        # Add story choices
        for i, choice in enumerate(choices):
            all_options.append(choice)
            option_types.append(('story', choice))

        # Add custom action option
        if include_custom:
            all_options.append("[Custom action]")
            option_types.append(('custom', None))

        # Add navigation options
        if include_navigate and connections:
            for conn in connections:
                all_options.append(f"Go to {conn}")
                option_types.append(('navigate', conn))

        # Display options
        for i, option in enumerate(all_options, 1):
            print(f"  {i}. {option}")

        print()

        while True:
            try:
                choice = input("Select an option: ").strip()
                choice_num = int(choice)
                if 1 <= choice_num <= len(all_options):
                    choice_type, choice_value = option_types[choice_num - 1]

                    if choice_type == 'custom':
                        custom_action = UI.get_input("What do you do?")
                        if custom_action:
                            return ('custom', custom_action)
                        else:
                            print("Action cancelled")
                            continue
                    else:
                        return (choice_type, choice_value)
                else:
                    print(f"Please enter a number between 1 and {len(all_options)}")
            except ValueError:
                print("Please enter a valid number")
            except KeyboardInterrupt:
                print("\nReturning to menu...")
                return ('cancel', None)

    @staticmethod
    def display_location_menu(location_name: str, connections: List[Dict]) -> Tuple[str, Optional[str]]:
        """
        Display location interaction menu.

        Returns:
            Tuple of (action_type, action_value)
            action_type can be: 'navigate', 'interact', 'talk', 'back'
        """
        UI.print_separator()
        print(f"\nYou are in: {location_name}\n")
        print("What do you want to do?\n")

        options = []
        option_types = []

        # Navigation options
        for conn in connections:
            direction = conn.get('direction', '')
            name = conn.get('name', '')
            options.append(f"Go {direction} to {name}")
            option_types.append(('navigate', name))

        # Other actions
        options.append("[Interact with location]")
        option_types.append(('interact', None))

        options.append("[Back to story]")
        option_types.append(('back', None))

        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")

        print()

        while True:
            try:
                choice = input("Select an option: ").strip()
                choice_num = int(choice)
                if 1 <= choice_num <= len(options):
                    action_type, action_value = option_types[choice_num - 1]

                    if action_type == 'interact':
                        custom_action = UI.get_input("What do you do?")
                        if custom_action:
                            return ('interact', custom_action)
                        else:
                            print("Action cancelled")
                            continue
                    else:
                        return (action_type, action_value)
                else:
                    print(f"Please enter a number between 1 and {len(options)}")
            except ValueError:
                print("Please enter a valid number")
            except KeyboardInterrupt:
                print("\nReturning...")
                return ('back', None)

    @staticmethod
    def show_message(message: str):
        """Display a message to the user."""
        print(f"\n{message}\n")

    @staticmethod
    def show_error(error: str):
        """Display an error message."""
        print(f"\n❌ Error: {error}\n")

    @staticmethod
    def show_success(message: str):
        """Display a success message."""
        print(f"\n✓ {message}\n")

    @staticmethod
    def pause():
        """Wait for user to press Enter."""
        try:
            input("\nPress Enter to continue...")
        except KeyboardInterrupt:
            pass
