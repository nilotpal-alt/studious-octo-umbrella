# Python Fighting Game

A simple 2-player fighting game built with Python and Pygame.

## Features

- Two-player local multiplayer
- Smooth character movement and jumping
- Attack system with hit detection
- Health bars for both players
- Victory screen with restart option
- Responsive controls

## Installation

1. Make sure you have Python 3 installed
2. Install pygame:
```bash
pip install pygame
```

## How to Play

Run the game:
```bash
python3 fighting_game.py
```

### Controls

**Player 1 (Red Fighter - Left Side):**
- Move Left: A
- Move Right: D
- Jump: W
- Attack: F

**Player 2 (Blue Fighter - Right Side):**
- Move Left: Left Arrow
- Move Right: Right Arrow
- Jump: Up Arrow
- Attack: Enter

### Gameplay

- Each player starts with 100 health
- Get close to your opponent and press the attack button to deal damage
- Each successful hit deals 10 damage
- Players flash white when hit
- The first player to reduce their opponent's health to 0 wins
- Press SPACE to restart after a match ends

## Game Mechanics

- **Movement**: Players can move left and right freely across the screen
- **Jumping**: Press the jump button to leap into the air
- **Attacking**: Press the attack button to throw a punch. You must be within range of your opponent
- **Hit Detection**: Attacks have a visible hitbox that extends from the fighter in the direction they're facing
- **Cooldowns**: There's a brief cooldown between attacks to prevent spam
- **Hit Immunity**: After being hit, players have brief invulnerability frames

## Tips

- Time your attacks when your opponent is close
- Use movement to dodge incoming attacks
- Jump over your opponent to confuse them
- Watch the health bars to see who's winning

Enjoy the fight!
