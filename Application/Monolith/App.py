from typing import List
from typing import Callable

from Services.LogService import log, warn as _warn, info as _info, err as _err, LogTypes
from Services.TimerService import TimersController
from Services.ThreadService import ThreadsController
from Services.MessageService import Messenger
from Application import Module

from Utils.Bases import LoggerBase


class App():
    """
    Main module in a monolithic architecture. Connect inner apps and host services to one another
    """

    __logger: LoggerBase = None
    __messenger = None
    __timers = None
    __threads = None
    __modules : List[Module]
    __remote_modules: dict

    def getLogger(self): return self.__logger
    def getMessenger(self): return self.__messenger
    def getThreads(self): return self.__threads

    def __init__(self, use_logger=True, use_messages=True, use_timers=True, use_threads=True):
        if use_logger:
            self.__logger = LoggerBase()
        if use_threads:
            self.__threads = ThreadsController()
        if use_timers:
            self.__timers = TimersController()
        if use_messages:
            self.__messenger = Messenger()
        self.__modules = []
        self.__remote_modules = {}

    def connect(self, *modules: Module, pid: str = None):
        if not pid:
            self.__modules.extend(modules)
            for m in modules:
                m.connectToMainApp(self)
        else:
            for m in modules:
                self.__remote_modules[pid] = m
                _info(f"Module {m.__class__.__name__} registered for process {pid}")

    def main(self, *args, **kwargs):
        self.info("blank")

    def executeModules(self):
        for m in self.__modules:
            m.main()

    def subscribe(self, message: str, func: Callable):
        self.__messenger.subscribe(message, func)

    def send(self, message: str, *args, **kwargs):
        self.__messenger.send(message, *args, **kwargs)

    def info(self, message: str):
        _info(message)

    def warn(self, message: str):
        _warn(message)

    def err(self, message: str):
        _err(message)
