🐍 Ultimate Snake Game

A Python-based Snake Game developed using Pygame, featuring multiple difficulty levels, bonus food, obstacles, sound effects and high-score tracking.

How the Game Works

Objective

The objective is to control the snake using arrow keys, collect food items, increase your score and reach the highest possible level without hitting obstacles, walls or the snake's own body.

Setup

- The game window has dimensions of 800 × 640 pixels.
- The snake starts with three body segments.
- Food appears randomly on the game board.
- The player can choose Easy, Medium or Hard difficulty.

Gameplay Mechanics

1. Snake Movement
   
   - The snake moves continuously in the selected direction.
   - Arrow keys control its movement.
   - The snake grows when it eats food.

2. Eating Food
   
   - Red food gives 1 point.
   - Purple bonus food gives 5 points.
   - Bonus food disappears after approximately 6 seconds if not collected.

3. Scoring and Levels
   
   - Every 5 points increases the game level.
   - Snake speed increases with each new level.
   - One new obstacle is added whenever the level increases.

4. Game Over Conditions
   
   - Collision with the game-board boundaries.
   - Collision with the snake's own body.
   - Collision with obstacles.

Features

- Three difficulty levels: Easy, Medium and Hard.
- Interactive main menu.
- Normal and bonus food system.
- Automatic level progression.
- Dynamic speed increase.
- Random obstacle generation.
- Score and high-score tracking.
- High-score storage using file handling.
- Sound effects.
- Pause and resume functionality.
- Game-over screen.
- Keyboard and mouse interaction.

Controls

Key| Action
UP| Move Up
DOWN| Move Down
LEFT| Move Left
RIGHT| Move Right
P| Pause / Resume
R| Restart
ESC| Main Menu
ENTER| Play Again

Technologies Used

- Python 3
- Pygame
- Random
- OS
- Math
- Array

Installation

Requirements

Before running the game, make sure you have:

- Python 3.x
- Pygame library

Installation Steps

1. Clone the repository:

git clone https://github.com/KeerthanaN/Ultimate-Snake-Game.git

2. Open the project folder:

cd Ultimate-Snake-Game

3. Install the required library:

pip install -r requirements.txt

4. Run the game:

python snake_game.py

Project Structure

Ultimate-Snake-Game/
│
├── snake_game.py
├── README.md
├── requirements.txt
└── highscore.txt

Future Improvements

- Background music.
- More levels and obstacle patterns.
- Improved animations and graphics.
- Leaderboard functionality.
- Additional game customization options.

About the Project

Project Name: Ultimate Snake Game

Programming Language: Python

Library: Pygame

Project Type: Desktop Application / Game Development

Developer: Keerthan N