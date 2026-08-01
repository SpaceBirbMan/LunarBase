from enum import Enum

class LogTypes(Enum):
    UNK = -1
    INFO = 0
    WARN = 1
    ERR = 2

def log(message: str, log_type = LogTypes.INFO, name = ""):

    if name != "": name = f"[{name}] "
    match log_type:
        case LogTypes.INFO:
            print(f"[{log_type.name}] {name}{message}", flush=True)
        case LogTypes.WARN:
            print(f"[{log_type.name}] {name}{message}", flush=True)
        case LogTypes.ERR:
            print(f"[{log_type.name}] {name}{message}", flush=True)
        case _:
            print(f"[{LogTypes.UNK.name}] {name}{message}", flush=True)

def info(message: str):
    log(message, LogTypes.INFO)

def warn(message: str):
    log(message, LogTypes.WARN)

def err(message: str):
    log(message, LogTypes.ERR)

def divider(): print("-------------------------------", flush=True)