from Application.Module import Module
from Services.LogService import info, warn, err
from Utils.Decorators import safe

from TestProject.unit1_sub import Unit1Sub


class Unit1(Module):

    @safe
    def foo(self):
        print("foo")

    @safe
    def on_load_done(self, name):
        info(f"load completed: {name}")

    def main(self):
        warn("бебебе")

        self.subscribe("load_done", self.on_load_done)
        self.subscribe("test_m", self.foo)

        self.connect(Unit1Sub())
        self.executeModules()


