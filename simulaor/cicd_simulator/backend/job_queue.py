from collections import deque
from datetime import datetime
import uuid

class Job:
    def __init__(self, developer: str, repo: str, branch: str):
        self.job_id = str(uuid.uuid4())
        self.developer = developer
        self.repo = repo
        self.branch = branch
        self.created_at = datetime.now()
        self.status = "queued"

    def to_dict(self) -> dict:
        return {
            "job_id": self.job_id,
            "developer": self.developer,
            "repo": self.repo,
            "branch": self.branch,
            "created_at": self.created_at,
            "status": self.status
        }

    def __repr__(self):
        return f"Job({self.job_id}, {self.developer}, {self.repo}, {self.branch}, {self.status})"


class JobQueue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, job: Job):
        self.queue.append(job)

    def dequeue(self) -> Job | None:
        return self.queue.popleft() if not self.is_empty() else None

    def peek(self) -> Job | None:
        return self.queue[0] if not self.is_empty() else None

    def is_empty(self) -> bool:
        return len(self.queue) == 0

    def size(self) -> int:
        return len(self.queue)

    def get_all(self) -> list[Job]:
        return list(self.queue)  # Returns a snapshot of the queue without removing items