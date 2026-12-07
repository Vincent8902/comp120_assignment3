"""Base classes and falling objects for Star Catcher.

ABSTRACTION : GameObject and FallingObject are abstract classes (abc module).
INHERITANCE : Asteroid, Star and ShieldPowerUp inherit from FallingObject,
              which inherits from GameObject.
POLYMORPHISM: every falling object implements draw() and on_catch(), each
              with its own behaviour.
"""
import math
from abc import ABC, abstractmethod


class GameObject(ABC):
    """Abstract parent of everything that is drawn on the canvas."""

    def __init__(self, canvas, x, y, width, height):
        self._canvas = canvas
        self._x = x
        self._y = y
        self._width = width
        self._height = height
        self._item = None  # canvas item id, created on first draw()

    @abstractmethod
    def draw(self):
        """Create or refresh the canvas item for this object."""

    @abstractmethod
    def update(self):
        """Advance the object by one game tick."""

    def get_bounds(self):
        """Return (left, top, right, bottom) of the bounding box."""
        return (self._x, self._y, self._x + self._width, self._y + self._height)

    def collides_with(self, other):
        """Axis-aligned bounding-box collision test."""
        l1, t1, r1, b1 = self.get_bounds()
        l2, t2, r2, b2 = other.get_bounds()
        return r1 >= l2 and l1 <= r2 and b1 >= t2 and t1 <= b2

    def remove(self):
        """Delete the canvas item."""
        if self._item is not None:
            self._canvas.delete(self._item)
            self._item = None


class FallingObject(GameObject):
    """Abstract object that falls from the top of the screen."""

    def __init__(self, canvas, x, speed, size=30):
        super().__init__(canvas, x, -size, size, size)
        self._speed = speed

    def update(self):
        self._y += self._speed

    def is_off_screen(self, canvas_height):
        return self._y > canvas_height

    @abstractmethod
    def on_catch(self, player, score_manager):
        """Apply this object's effect and return a feedback message."""


class Asteroid(FallingObject):
    """Hazard: costs the player a life unless a shield absorbs it."""

    def draw(self):
        coords = self.get_bounds()
        if self._item is None:
            self._item = self._canvas.create_oval(
                *coords, fill="gray40", outline="gray20", width=2)
        else:
            self._canvas.coords(self._item, *coords)

    def on_catch(self, player, score_manager):
        if player.take_damage(1):
            return "Ouch! -1 life"
        return "Shield absorbed the asteroid!"


class Star(FallingObject):
    """Collectible: gives one point."""

    def _points(self):
        cx = self._x + self._width / 2
        cy = self._y + self._height / 2
        pts = []
        for i in range(10):
            radius = self._width / 2 if i % 2 == 0 else self._width / 4
            angle = math.pi / 5 * i - math.pi / 2
            pts += [cx + radius * math.cos(angle), cy + radius * math.sin(angle)]
        return pts

    def draw(self):
        if self._item is None:
            self._item = self._canvas.create_polygon(
                self._points(), fill="gold", outline="orange", width=2)
        else:
            self._canvas.coords(self._item, *self._points())

    def on_catch(self, player, score_manager):
        score_manager.add_points(1)
        return "+1 point"


class ShieldPowerUp(FallingObject):
    """Power-up: protects the player from the next asteroid."""

    def draw(self):
        coords = self.get_bounds()
        if self._item is None:
            self._item = self._canvas.create_rectangle(
                *coords, fill="lime green", outline="dark green", width=3)
        else:
            self._canvas.coords(self._item, *coords)

    def on_catch(self, player, score_manager):
        player.activate_shield()
        return "Shield on!"
