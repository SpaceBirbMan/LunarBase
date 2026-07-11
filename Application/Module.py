
class App: pass

class Module:

    __main_module: App = None

    def getApp(self):
        return self.__main_module

    def connectToMainApp(self, main: App):
        self.__main_module = main

    def main(self): self.__main_module.info("blank")