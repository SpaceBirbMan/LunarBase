from typing import List

from Services.LogService import Logger, LogTypes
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

    def __init__(self, use_logger=True, use_messages=True, use_timers=True, use_threads=True):
        if use_logger: self.__logger = Logger()
        if use_threads: self.__threads = ThreadsController
        if use_timers: self.__timers = TimersController
        if use_messages: self.__messenger = Messenger
        self.__modules = []

    def log(self, m: str, t: LogTypes):
        if self.__logger:
            self.__logger.log(m, t)

    def info(self, m: str):
        self.log(m, LogTypes.INFO)

    def warn(self, m: str):
        self.log(m, LogTypes.WARN)

    def err(self, m: str):
        self.log(m, LogTypes.ERR)

    def connect(self, *modules: Module):
        self.__modules.extend(modules)
        for m in modules: m.connectToMainApp(self)

    def main(self, *args, **kwargs): self.info("blank")

    def executeModules(self):
        for m in self.__modules: m.main()