import threading
from typing import Callable, List


class ThreadsController:

    def __init__(self):
        self._threads: List[threading.Thread] = []

    def run(self, target: Callable, *args, **kwargs) -> threading.Thread:
        thread = threading.Thread(target=target, args=args, kwargs=kwargs)
        thread.start()
        self._threads.append(thread)
        return thread

    def join_all(self):
        for thread in self._threads:
            thread.join()
