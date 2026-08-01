import threading
from typing import Callable, List

class Timer:

    def __init__(self, is_loop: bool): pass
    def addKeypoint(self): pass
    def removeKeypoint(self): pass
    def execute(self, delay, func: Callable): pass
    def makeLoop(self): pass
    def breakLoop(self): pass
    def pause(self): pass
    def unpause(self): pass
    def stop(self): pass
    def start(self): pass
    def restart(self):
        self.stop()
        self.start()
    def seek(self): pass

class TimersController:

    def __init__(self):
        self._timers: List[threading.Timer] = []

    def schedule(self, delay: float, callback: Callable, *args, **kwargs) -> threading.Timer:
        timer = threading.Timer(delay, callback, args=args, kwargs=kwargs)
        timer.start()
        self._timers.append(timer)
        return timer

    def cancel_all(self):
        for timer in self._timers:
            timer.cancel()