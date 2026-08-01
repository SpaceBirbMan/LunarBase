from typing import Callable, List

from Services.LogService import log, info, warn, err

class App: pass

class Module:

    __main_module: App = None

    def getApp(self):
        return self.__main_module

    def connectToMainApp(self, main: App):
        self.__main_module = main

    def connect(self, *modules: "Module"):
        if not hasattr(self, "_submodules"):
            self._submodules: List["Module"] = []
        self._submodules.extend(modules)
        for module in modules:
            module.connectToMainApp(self.__main_module)

    def executeModules(self):
        for module in getattr(self, "_submodules", []):
            module.main()

    def getThreads(self):
        return self.__main_module.getThreads()

    def subscribe(self, message: str, func: Callable):
        self.__main_module.subscribe(message, func)

    def send(self, message: str, *args, **kwargs):
        self.__main_module.send(message, *args, **kwargs)

    def main(self): self.__main_module.info("blank")