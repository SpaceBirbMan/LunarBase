import time

from Application.Module import Module
from Services.LogService import info
from Utils.Decorators import safe


class Unit2(Module):

    @safe
    def main(self):
        info("Unit2 started in child process")
        for i in range(5):
            print(f"[Unit2] tick {i}", flush=True)
            time.sleep(0.1)
        print("[Unit2] finished", flush=True)


def run_unit2():
    Unit2().main()


if __name__ == "__main__":
    run_unit2()
