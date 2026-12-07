"""Game class: window, game loop, spawning, collisions and screens."""
import random
import tkinter as tk

from game_objects import Asteroid, Star, ShieldPowerUp
from player import Player
from score_manager import ScoreManager

WIDTH = 600
HEIGHT = 400
TICK_MS = 30


class Game:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Star Catcher")
        self.window.resizable(False, False)
        self.canvas = tk.Canvas(self.window, width=WIDTH, height=HEIGHT,
                                bg="midnight blue")
        self.canvas.pack()

        self.player = Player(self.canvas, WIDTH / 2 - 40, HEIGHT - 40, WIDTH)
        self.score_manager = ScoreManager()
        self.falling_objects = []
        self.state = "start"        # start / playing / paused / won / lost
        self.frame = 0
        self.message = ""
        self.message_timer = 0
        self.pressed = set()

        self.window.bind("<KeyPress>", self._on_key_press)
        self.window.bind("<KeyRelease>", self._on_key_release)
        self._show_screen()

    # ---------- input ----------
    def _on_key_press(self, event):
        key = event.keysym
        if key in ("Left", "Right", "a", "d", "A", "D"):
            self.pressed.add(key.lower())
            self._update_direction()
        elif key == "Return" and self.state == "start":
            self.state = "playing"
        elif key in ("p", "P") and self.state in ("playing", "paused"):
            self.state = "paused" if self.state == "playing" else "playing"
        elif key in ("r", "R") and self.state in ("won", "lost", "paused"):
            self._restart()

    def _on_key_release(self, event):
        self.pressed.discard(event.keysym.lower())
        self._update_direction()

    def _update_direction(self):
        left = "left" in self.pressed or "a" in self.pressed
        right = "right" in self.pressed or "d" in self.pressed
        self.player.set_direction(int(right) - int(left))

    # ---------- game flow ----------
    def _restart(self):
        for obj in self.falling_objects:
            obj.remove()
        self.falling_objects.clear()
        self.player.reset()
        self.score_manager.reset()
        self.frame = 0
        self.message = ""
        self.state = "playing"

    def _spawn(self):
        level = self.score_manager.get_level()
        speed = 3 + level * 1.5
        x = random.randint(0, WIDTH - 30)
        roll = random.random()
        if roll < 0.55:
            obj = Asteroid(self.canvas, x, speed)
        elif roll < 0.93:
            obj = Star(self.canvas, x, speed)
        else:
            obj = ShieldPowerUp(self.canvas, x, speed)
        self.falling_objects.append(obj)

    def _tick(self):
        self.frame += 1
        level = self.score_manager.get_level()
        if self.frame % max(10, 28 - 3 * level) == 0:
            self._spawn()

        self.player.update()
        for obj in self.falling_objects[:]:
            obj.update()                       # polymorphic call
            if self.player.collides_with(obj):
                self._show_message(obj.on_catch(self.player, self.score_manager))
                obj.remove()
                self.falling_objects.remove(obj)
            elif obj.is_off_screen(HEIGHT):
                obj.remove()
                self.falling_objects.remove(obj)

        if not self.player.is_alive():
            self.state = "lost"
        elif self.score_manager.has_won():
            self.state = "won"

    def _show_message(self, text):
        self.message = text
        self.message_timer = 30

    # ---------- drawing ----------
    def _draw(self):
        self.player.draw()
        for obj in self.falling_objects:
            obj.draw()                         # polymorphic call
        self._draw_hud()
        self._show_screen()

    def _draw_hud(self):
        self.canvas.delete("hud")
        sm = self.score_manager
        self.canvas.create_text(10, 15, anchor="w", fill="white", tag="hud",
                                font=("Arial", 13),
                                text=f"Score: {sm.get_score()}/{sm.WIN_SCORE}"
                                     f"   Level: {sm.get_level()}")
        shield = "  [SHIELD]" if self.player.has_shield() else ""
        self.canvas.create_text(WIDTH - 10, 15, anchor="e", fill="white",
                                tag="hud", font=("Arial", 13),
                                text=f"Lives: {self.player.get_lives()}{shield}"
                                     f"   Best: {sm.get_high_score()}")
        if self.message_timer > 0:
            self.canvas.create_text(WIDTH / 2, 50, fill="yellow", tag="hud",
                                    font=("Arial", 14, "bold"),
                                    text=self.message)
            self.message_timer -= 1

    def _show_screen(self):
        self.canvas.delete("overlay")
        texts = {
            "start": ("STAR CATCHER",
                      "Catch stars, dodge asteroids, grab green shields.\n"
                      "Reach 30 points to win.\n"
                      "Move: Left/Right or A/D   Pause: P\n"
                      "Press ENTER to start"),
            "paused": ("PAUSED", "Press P to resume or R to restart"),
            "won": ("YOU WIN!", "Final score: "
                    f"{self.score_manager.get_score()}\nPress R to play again"),
            "lost": ("GAME OVER", "Final score: "
                     f"{self.score_manager.get_score()}\nPress R to try again"),
        }
        if self.state in texts:
            title, body = texts[self.state]
            self.canvas.create_rectangle(80, 90, WIDTH - 80, HEIGHT - 90,
                                         fill="black", outline="white",
                                         tag="overlay")
            self.canvas.create_text(WIDTH / 2, 130, text=title, fill="gold",
                                    font=("Arial", 26, "bold"), tag="overlay")
            self.canvas.create_text(WIDTH / 2, 215, text=body, fill="white",
                                    font=("Arial", 12), justify="center",
                                    tag="overlay")

    # ---------- main loop ----------
    def _loop(self):
        if self.state == "playing":
            self._tick()
        self._draw()
        self.window.after(TICK_MS, self._loop)

    def run(self):
        self._loop()
        self.window.mainloop()
