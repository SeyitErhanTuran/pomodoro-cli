import time
from typing import Callable


class PomodoroTimer:
    """
    Blocking countdown timer.
    No UI logic allowed here.
    """

    def __init__(self, seconds: int, on_tick: Callable[[], None]) -> None:
        self.seconds = seconds
        self.on_tick = on_tick

    def start(self) -> None:
        for _ in range(self.seconds):
            time.sleep(1)
            self.on_tick()
