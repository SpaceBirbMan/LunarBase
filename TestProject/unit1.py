from Application.Module import Module

class Unit1(Module):

    def main(self):
        self.getApp().warn("бебебе")

        # именно модуль говорит, когда он может вызвать своё содержимое, а когда нет