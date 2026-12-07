"""Player class for Star Catcher.

ENCAPSULATION: lives and shield are private (name-mangled) attributes that
can only be changed through methods such as take_damage() and
activate_shield().
INHERITANCE  : Player inherits from GameObject.
"""
from game_objects import GameObject


class Player(GameObject):
    """The spaceship controlled by the player."""

    START_LIVES = 3

    def __init__(self, canvas, x, y, canvas_width):
        super().__init__(canvas, x, y, 80, 18)
        self.__lives = Player.START_LIVES   # private
        self.__shield = False               # private
        self.__speed = 12                   # private
        self.__direction = 0                # -1 left, 0 stop, +1 right
        self.__canvas_width = canvas_width
        self.__start_x = x

    # ---- controlled access (getters) ----
    def get_lives(self):
        return self.__lives

    def has_shield(self):
        return self.__shield

    def is_alive(self):
        return self.__lives > 0

    # ---- controlled modification ----
    def set_direction(self, direction):
        """Direction must be -1, 0 or 1."""
        if direction in (-1, 0, 1):
            self.__direction = direction

    def take_damage(self, amount):
        """Return True if lives were lost, False if the shield absorbed it."""
        if self.__shield:
            self.__shield = False
            return False
        self.__lives = max(0, self.__lives - amount)
        return True

    def activate_shield(self):
        self.__shield = True

    def reset(self):
        self.__lives = Player.START_LIVES
        self.__shield = False
        self.__direction = 0
        self._x = self.__start_x

    # ---- GameObject interface ----
    # Move the ship by speed and keep it inside the screen
    def update(self):
        self._x += self.__direction * self.__speed
        self._x = max(0, min(self.__canvas_width - self._width, self._x))

    def draw(self):
        coords = self.get_bounds()
        color = "cyan" if self.__shield else "royal blue"
        if self._item is None:
            self._item = self._canvas.create_rectangle(
                *coords, fill=color, outline="white", width=2)
        else:
            self._canvas.coords(self._item, *coords)
            self._canvas.itemconfig(self._item, fill=color)
