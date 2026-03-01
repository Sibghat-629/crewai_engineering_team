from typing import Dict

class CoreEngine:
    def __init__(self) -> None:
        """Initialize the game state, difficulty levels, and leaderboards."""
        self.game_state = {}
        self.leaderboard = {"local": {}, "global": {}}
        self.difficulty = 1
        self.score = 0

    def start_new_game(self, user_id: str) -> None:
        """Initializes a new game for a given user, resetting score and game state."""
        self.game_state[user_id] = {"snake_position": [(0, 0)], "direction": "right", "obstacles": [], "power_ups": []}
        self.score = 0
    
    def move(self, direction: str) -> bool:
        """Updates the snake's position in the specified direction ('up', 'down', 'left', 'right'), returns `True` if the move is valid, `False` otherwise."""
        # Implementation of move logic to check directional change and validate move
        # Placeholder for real logic
        return True

    def check_collisions(self) -> bool:
        """Checks whether the snake has collided with itself or an obstacle, returning `True` if a collision is detected, `False` otherwise."""
        # Logic to check for collisions with itself or obstacles
        # Placeholder for real logic
        return False

    def update_game_state(self) -> None:
        """Updates the game state, including placing new obstacles and power-ups based on difficulty."""
        # Placeholder for update logic
        pass

    def get_score(self) -> int:
        """Returns the current score of the player."""
        return self.score

    def save_high_score(self, user_id: str, score: int) -> None:
        """Saves the current high score of a user locally and updates the global leaderboard if applicable."""
        if user_id not in self.leaderboard["local"] or score > self.leaderboard["local"][user_id]:
            self.leaderboard["local"][user_id] = score
        if score > self.leaderboard["global"].get("high_score", 0):
            self.leaderboard["global"] = {"user_id": user_id, "high_score": score}

    def load_leaderboard(self) -> Dict:
        """Loads and returns the current leaderboard data."""
        return self.leaderboard

    def get_game_state(self) -> Dict:
        """Returns the current game state for rendering in the frontend."""
        return self.game_state