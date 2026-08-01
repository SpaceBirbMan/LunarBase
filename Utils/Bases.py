from Services.LogService import LogTypes, log, info, warn, err


class LoggerBase:

    def log(self, message: str, log_type: LogTypes = LogTypes.INFO):
        log(message, log_type)

    def info(self, message: str):
        info(message)

    def warn(self, message: str):
        warn(message)

    def err(self, message: str):
        err(message)
