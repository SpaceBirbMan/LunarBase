import sys
from pathlib import Path

from Application.Monolith.App import App
from Utils.Decorators import safe, mainclass
from Services.LogService import info, warn, err
from Application.Multiprocess.Process import Process as proc

from TestProject.unit1 import Unit1
from TestProject.unit2 import run_unit2

@mainclass("main")
class TestApplication(App):

    unit2_proc = proc(run_unit2)

    def __init__(self):
        super().__init__()
        self.connect(Unit1())

    @safe
    def main(self):
        info("hello world!")
        self.unit2_proc.tryStart()
        self.executeModules()
        for i in range(0, 5):
            self.send("test_m")
        self.unit2_proc.wait()

if __name__ == '__main__': # important shih for multiprocessing
    TestApplication()
