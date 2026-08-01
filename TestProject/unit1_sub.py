import time

from Application.Module import Module
from Services.LogService import info
from Utils.Decorators import safe


class Unit1Sub(Module):

    @safe
    def _load(self, name: str, duration: float):
        info(f"[{name}] loading started")
        time.sleep(duration)
        info(f"[{name}] loading finished")
        self.send("load_done", name)

    def main(self):
        threads = self.getThreads()
        threads.run(self._load, "textures", 0.3)
        threads.run(self._load, "config", 0.5)
        threads.join_all()
