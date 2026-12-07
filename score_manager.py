"""ScoreManager: keeps score, level and high score.

ENCAPSULATION: score and high score are private; they only change through
add_points() and reset().
"""


class ScoreManager:
    POINTS_PER_LEVEL = 10
    WIN_SCORE = 30

    def __init__(self):
        self.__score = 0
        self.__high_score = 0

    def add_points(self, points):
        if points > 0:
            self.__score += points
            self.__high_score = max(self.__high_score, self.__score)

    def get_score(self):
        return self.__score

    def get_high_score(self):
        return self.__high_score

    def get_level(self):
        return 1 + self.__score // ScoreManager.POINTS_PER_LEVEL

    def has_won(self):
        return self.__score >= ScoreManager.WIN_SCORE

    def reset(self):
        """New game: score resets, high score is kept."""
        self.__score = 0
