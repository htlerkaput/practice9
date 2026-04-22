"""
ball.py - Ball model for the Moving Ball game.
Handles position, movement, and boundary enforcement.
"""


class Ball:
    """
    Represents a circular ball on screen.

    Parameters
    ----------
    x, y         : initial centre position (pixels)
    radius       : ball radius in pixels (default 25 → 50×50 bounding box)
    step         : pixels moved per key press (default 20)
    screen_w/h   : screen dimensions used for boundary checks
    """

    def __init__(self,
                 x: int, y: int,
                 radius: int = 25,
                 step: int = 20,
                 screen_w: int = 800,
                 screen_h: int = 600):
        self.x        = x
        self.y        = y
        self.radius   = radius
        self.step     = step
        self.screen_w = screen_w
        self.screen_h = screen_h

    # ------------------------------------------------------------------
    # Movement methods – each checks the boundary before applying delta
    # ------------------------------------------------------------------

    def move_up(self) -> None:
        """Move the ball up by one step; ignore if it would leave the screen."""
        new_y = self.y - self.step
        if new_y - self.radius >= 0:          # top edge check
            self.y = new_y

    def move_down(self) -> None:
        """Move the ball down by one step; ignore if it would leave the screen."""
        new_y = self.y + self.step
        if new_y + self.radius <= self.screen_h:   # bottom edge check
            self.y = new_y

    def move_left(self) -> None:
        """Move the ball left by one step; ignore if it would leave the screen."""
        new_x = self.x - self.step
        if new_x - self.radius >= 0:          # left edge check
            self.x = new_x

    def move_right(self) -> None:
        """Move the ball right by one step; ignore if it would leave the screen."""
        new_x = self.x + self.step
        if new_x + self.radius <= self.screen_w:   # right edge check
            self.x = new_x

    # ------------------------------------------------------------------
    # Convenience
    # ------------------------------------------------------------------

    @property
    def position(self) -> tuple[int, int]:
        """Return (x, y) centre of the ball."""
        return (self.x, self.y)
