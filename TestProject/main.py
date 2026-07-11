from Application.Monolith.App import App
from Utils.Decorators import safe, mainclass

from TestProject.unit1 import Unit1

@mainclass("main")
class TestApplication(App):

    def __init__(self):
        super().__init__()
        self.connect(Unit1())

    @safe
    def main(self):
        self.info("hello world!")
        self.executeModules()

TestApplication()