```markdown
# FastAPI Game Server

## Overview
This project is a game server built using FastAPI. It features a `CoreEngine` class responsible for managing game state, scoreboard, and player interactions. The project includes a responsive frontend UI to interact with the game. This README provides setup instructions, API documentation, and a guide on using the UI.

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Installation
1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/your-repo.git
   cd your-repo
   ```

2. **Setup Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Server**
   ```bash
   uvicorn main:app --reload
   ```
   The server will start and be accessible at `http://127.0.0.1:8000`.

## FastAPI Endpoints

### `/start`
- **Method**: POST
- **Description**: Starts a new game for a user.
- **Request Body**:
  ```json
  {
    "user_id": "string"
  }
  ```
- **Responses**:
  - `200 OK`: Game started successfully.

### `/move`
- **Method**: POST
- **Description**: Moves the player in the specified direction.
- **Request Body**:
  ```json
  {
    "user_id": "string",
    "direction": "string"
  }
  ```
- **Responses**:
  - `200 OK`: Move registered.
  - `400 Bad Request`: Invalid direction.

### `/score`
- **Method**: GET
- **Description**: Retrieves the current score for a user.
- **Parameters**:
  - `user_id`: The ID of the user.
- **Responses**:
  - `200 OK`: Returns the score.

### `/leaderboard`
- **Method**: GET
- **Description**: Retrieves the global and local leaderboard.
- **Responses**:
  - `200 OK`: Returns leaderboard data.

## Frontend UI Usage

### Accessing the UI
Once the server is running, open your web browser and navigate to `http://127.0.0.1:8000/docs` to access the FastAPI interactive documentation.

### User Interaction
- **Starting the Game**: Use the `/start` endpoint to initiate your game session.
- **Making a Move**: Use the `/move` endpoint to interact with the game by moving the player character.
- **Checking the Score**: Use the `/score` endpoint to get your current game score.
- **Viewing the Leaderboard**: The `/leaderboard` endpoint provides access to the leaderboard data, showing top scores.

### Frontend Features
- **Responsive Design**: The UI adapts to different screen sizes, providing an optimal user experience across devices.
- **Visuals**: The frontend incorporates a modern glass effect for aesthetic appeal.
- **Accessibility**: Make use of ARIA attributes for better accessibility.

## Unit Testing

This project uses Python's `unittest` framework for testing the `CoreEngine` class to ensure reliability and robustness. Tests cover key functionalities like game initialization, movement, collision detection, and score management.

### Running Unit Tests
```bash
python -m unittest discover tests/
```

### Test Coverage
- **Game Initialization**: Ensures new games start with expected parameters.
- **User Movements**: Validates player movements within the game.
- **Collision Management**: Checks for correct collision detection.
- **Score Management**: Tests for correct scoring and leaderboard functionalities.

## Contribution
Feel free to submit issues or pull requests to contribute to the project. Ensure that your code adheres to the current design patterns and includes relevant tests.

## License
This project is licensed under the MIT License.

```

This README.md provides a comprehensive guide for developers and users to understand, set up, and utilize the game server, ensuring clarity and accessibility.