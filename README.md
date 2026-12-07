# Star Catcher

**Group members:** Anthony, Encheng, Samuel
**GitHub repository:** https://github.com/Vincent8902/comp120_assignment3

## Description and objective
Star Catcher is a 2D arcade game made with Python and Tkinter. You fly a spaceship at the bottom of the screen. Stars, asteroids and shield power-ups fall from the top. **Objective: collect 30 points (stars) before you lose all 3 lives.**

## Game rules
- Catching a **gold star** gives +1 point.
- Hitting a **gray asteroid** costs 1 life.
- Catching a **green shield** protects you from the next asteroid (ship turns cyan).
- Every 10 points the level goes up: objects fall faster and spawn more often.
- **Win:** reach 30 points. **Lose:** lives reach 0.
- The best score of the session is kept.

## How to run
1. Install Python 3.9 or newer (Tkinter is included on Windows/macOS; on Linux: `sudo apt install python3-tk`).
2. Open a terminal in the project folder.
3. Run: `python main.py`

## Controls
| Key | Action |
|---|---|
| Left / A | Move left |
| Right / D | Move right |
| Enter | Start game |
| P | Pause / resume |
| R | Restart (after win, loss or while paused) |

## Libraries used
`tkinter`, `random`, `math`, `abc` (all in the Python standard library).

## Files and main classes
| File | Class | Responsibility |
|---|---|---|
| `main.py` | – | Starts the game |
| `game.py` | `Game` | Window, game loop, spawning, collisions, HUD, start/win/lose screens |
| `player.py` | `Player` | Spaceship: movement, lives, shield |
| `game_objects.py` | `GameObject`, `FallingObject`, `Asteroid`, `Star`, `ShieldPowerUp` | Abstract bases and falling items |
| `score_manager.py` | `ScoreManager` | Score, level, high score, win check |

## OOP principles
- **Encapsulation:** `Player` keeps `__lives`, `__shield`, `__speed` private; they change only via `take_damage()`, `activate_shield()`, `set_direction()`, `reset()` and are read via `get_lives()`, `has_shield()`. `ScoreManager` keeps `__score` and `__high_score` private and changes them only through `add_points()` and `reset()`.
- **Inheritance:** `GameObject` is the parent of `Player` and `FallingObject`; `FallingObject` is the parent of `Asteroid`, `Star` and `ShieldPowerUp`. They reuse `get_bounds()`, `collides_with()`, `remove()` and `update()`.
- **Polymorphism:** `Asteroid`, `Star` and `ShieldPowerUp` each implement `draw()` and `on_catch()` differently. `Game` calls `obj.draw()` and `obj.on_catch(...)` on every object without checking its type.
- **Abstraction:** `GameObject(ABC)` declares abstract `draw()` and `update()`; `FallingObject(GameObject)` declares abstract `on_catch()`. Concrete classes must implement them.

## Group contributions
- **Anthony:** `player.py` (encapsulation), README.
- **Encheng:** `game_objects.py` (inheritance, abstraction, polymorphism).
- **Samuel:** `game.py` and `score_manager.py`, testing.

## Testing
Tested: start screen, movement and screen edges, star/asteroid/shield collisions, score and level changes, pause, win at 30 points, game over at 0 lives, restart.
