from enum import Enum
from Utils.Bases import LoggerBase

class LogTypes(Enum):
    UNK = -1
    INFO = 0
    WARN = 1
    ERR = 2

class Logger(LoggerBase):

    def __init__(self): pass

    def log(self, message: str, log_type = LogTypes.INFO):
        match log_type:
            case LogTypes.INFO:
                print(f"[{log_type.name}] {message}")
            case LogTypes.WARN:
                print(f"[{log_type.name}] {message}")
            case LogTypes.ERR:
                print(f"[{log_type.name}] {message}")
            case _:
                print(f"[{log_type.UNK.name}] {message}")

    def info(self, message: str):
        self.log(message, LogTypes.INFO)

    def warn(self, message: str):
        self.log(message, LogTypes.WARN)

    def err(self, message: str):
        self.log(message, LogTypes.ERR)