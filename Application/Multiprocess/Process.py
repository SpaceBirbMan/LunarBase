from multiprocessing import Process as MpProcess
from typing import Callable, Dict, Optional

from Services.LogService import info, warn, err
from Utils.Decorators import safe


class Process:

    def __init__(self, main_func: Callable = None):
        self._main_func = main_func
        self._mp_process: Optional[MpProcess] = None

    def connect(self, main_func: Callable):
        self._main_func = main_func

    @safe
    def tryStart(self) -> bool:
        if self._main_func is None:
            warn("Process: nothing to run")
            return False
        if self.is_alive():
            warn("Process: already running")
            return False
        self._mp_process = MpProcess(target=self._main_func, name="LunaProcess")
        self._mp_process.start()
        info(f"Process started, pid={self._mp_process.pid}")
        return True

    @safe
    def tryReload(self) -> bool:
        self.trySoftStop()
        return self.tryStart()

    @safe
    def trySoftStop(self):
        if self._mp_process and self._mp_process.is_alive():
            self._mp_process.terminate()
            self._mp_process.join(timeout=5)
            info("Process soft stopped")

    @safe
    def kill(self):
        if self._mp_process and self._mp_process.is_alive():
            self._mp_process.kill()
            self._mp_process.join(timeout=5)
            warn("Process killed")

    def getPid(self) -> Optional[int]:
        if self._mp_process:
            return self._mp_process.pid
        return None

    def is_alive(self) -> bool:
        return self._mp_process is not None and self._mp_process.is_alive()

    def wait(self, timeout: float = None):
        if self._mp_process:
            self._mp_process.join(timeout=timeout)


class ProcessBroker:

    def __init__(self):
        self._processes: Dict[str, Process] = {}

    def createProcess(self, name: str = None) -> Process:
        process = Process()
        if name:
            self._processes[name] = process
        return process

    def connectProcess(self, process: Process, main_func: Callable):
        process.connect(main_func)

    def getProcess(self, name: str) -> Optional[Process]:
        return self._processes.get(name)

    @safe
    def handleBadProcess(self, process: Process = None):
        targets = [process] if process else list(self._processes.values())
        for p in targets:
            if p and p.getPid() and not p.is_alive():
                warn(f"Handling bad process pid={p.getPid()}")
                p.kill()
