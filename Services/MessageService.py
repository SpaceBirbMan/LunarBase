from typing import Callable, Dict, List

from Services.LogService import info, divider


class Messenger:

    __subs__: Dict[str, List[Callable]] = {}

    def subscribe(self, m: str, f: Callable):
        if m not in self.__subs__:
            self.__subs__[m] = []
        self.__subs__[m].append(f)
        info(f"{m} - {f.__name__}")

    def send(self, m: str, *args, **kwargs):
        info(f"message '{m}' sent")
        callbacks = self.__subs__.get(m, [])
        for callback in callbacks:
            callback(*args, **kwargs)
        info(f"{len(callbacks)} function(s) executed")
        divider()

    def remove(self, m: str):
        self.__subs__.pop(m, None)