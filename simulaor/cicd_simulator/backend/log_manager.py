from datetime import datetime

class LogEntry:
    def __init__(self, level: str, stage: str, message: str):
        self.timestamp = datetime.now()
        self.level = level
        self.stage = stage
        self.message = message

    def __repr__(self):
        return f"[{self.timestamp.strftime('%H:%M:%S')}] [{self.level}] [{self.stage}] {self.message}"

class LogManager:
    def __init__(self):
        self.logs = []

    def add_log(self, level: str, stage: str, message: str):
        log_entry = LogEntry(level, stage, message)
        self.logs.append(log_entry)

    def get_all_logs(self) -> list[LogEntry]:
        return self.logs

    def filter_by_level(self, level: str) -> list[LogEntry]:
        return [log for log in self.logs if log.level == level]

    def filter_by_stage(self, stage: str) -> list[LogEntry]:
        return [log for log in self.logs if log.stage == stage]

    def search(self, keyword: str) -> list[LogEntry]:
        return [log for log in self.logs if keyword in log.message]

    def clear(self):
        self.logs.clear()