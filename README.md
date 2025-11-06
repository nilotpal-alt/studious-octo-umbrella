# Python Fighting Game 🥊

A 2D fighting game built with Python and Pygame featuring two-player local combat with health bars, attack mechanics, and smooth gameplay.

## Features

- **Two-Player Local Combat**: Battle against a friend on the same keyboard
- **Smooth Movement**: Run, jump, and move around the arena
- **Combat System**: Attack with hitboxes and deal damage to your opponent
- **Health Bars**: Visual health indicators for both players
- **Game States**: Menu screen, gameplay, and game over screens
- **Attack Cooldown**: Balanced combat with attack timing mechanics

## Requirements

- Python 3.x
- Pygame 2.x

## Installation

1. Install Python 3 if you haven't already
2. Install Pygame:
```bash
pip install pygame
```

## How to Run

```bash
python3 fighting_game.py
```

## Controls

### Player 1 (Red Fighter)
- **A/D**: Move left/right
- **W**: Jump
- **R/T**: Attack

### Player 2 (Blue Fighter)
- **Arrow Keys (←/→)**: Move left/right
- **Arrow Key (↑)**: Jump
- **Numpad 1/2**: Attack

### General Controls
- **SPACE**: Start game / Play again
- **Q**: Quit game

## Gameplay

1. **Start**: Press SPACE on the menu screen to begin
2. **Fight**: Use your controls to move, jump, and attack your opponent
3. **Win Condition**: Reduce your opponent's health to zero
4. **Play Again**: After a match ends, press SPACE to play again

## Game Mechanics

- **Health**: Each player starts with 100 HP
- **Attack Damage**: Each successful hit deals 10 damage
- **Attack Range**: 80 pixels in front of the fighter
- **Attack Cooldown**: 500ms between attacks
- **Gravity**: Realistic jumping and falling physics
- **Collision**: Players stay within screen bounds and on the ground

## Tips

- Time your attacks carefully - there's a cooldown between strikes
- Use jumping to dodge attacks
- Corner your opponent to limit their movement options
- Watch both health bars to track the match progress

## Technical Details

- **Screen Resolution**: 1000x600 pixels
- **Frame Rate**: 60 FPS
- **Game Engine**: Pygame
- **Language**: Python 3

## Future Enhancements

Potential features for future versions:
- Special moves and combos
- Multiple characters with unique abilities
- Sound effects and background music
- AI opponent for single-player mode
- Multiple arenas/backgrounds
- Power-ups and items
- Tournament mode

## License

This is a free educational project. Feel free to modify and enhance it!

---

Enjoy the game! 🎮
