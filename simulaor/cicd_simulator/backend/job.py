class Job:
    def __init__(self, job_id: str, developer: str, repo: str, branch: str, created_at: str, status: str = "queued"):
        self.job_id = job_id
        self.developer = developer
        self.repo = repo
        self.branch = branch
        self.created_at = created_at
        self.status = status

    def to_dict(self) -> dict:
        return {
            "job_id": self.job_id,
            "developer": self.developer,
            "repo": self.repo,
            "branch": self.branch,
            "created_at": self.created_at,
            "status": self.status
        }

    def __repr__(self) -> str:
        return f"Job({self.job_id}, {self.developer}, {self.repo}, {self.branch}, {self.created_at}, {self.status})"