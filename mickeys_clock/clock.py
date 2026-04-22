"""
clock.py - Clock logic for Mickey's Clock application.
Handles time retrieval and angle calculations for clock hands.
"""

import datetime
import math


class Clock:
    """Manages time and calculates rotation angles for clock hands."""

    def get_time(self):
        """Return current (minutes, seconds) from system clock."""
        now = datetime.datetime.now()
        return now.minute, now.second

    def minutes_angle(self, minutes):
        """
        Convert minutes (0-59) to a rotation angle in degrees.
        0 min  -> 0°  (pointing up)
        Each minute = 6° clockwise
        Pygame's rotate() is counter-clockwise, so we negate.
        """
        return -(minutes * 6)

    def seconds_angle(self, seconds):
        """
        Convert seconds (0-59) to a rotation angle in degrees.
        Same logic as minutes_angle.
        """
        return -(seconds * 6)
