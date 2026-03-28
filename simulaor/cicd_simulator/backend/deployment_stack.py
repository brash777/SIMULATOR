class DeploymentVersion:
    def __init__(self, version: str, deployed_at: datetime, deployed_by: str, description: str):
        self.version = version
        self.deployed_at = deployed_at
        self.deployed_by = deployed_by
        self.description = description

    def __repr__(self):
        return f"DeploymentVersion(version={self.version}, deployed_at={self.deployed_at}, deployed_by={self.deployed_by}, description={self.description})"


class DeploymentStack:
    def __init__(self):
        self.stack = []

    def push(self, version: DeploymentVersion):
        self.stack.append(version)

    def pop(self) -> DeploymentVersion | None:
        if not self.is_empty():
            return self.stack.pop()
        return None

    def peek(self) -> DeploymentVersion | None:
        if not self.is_empty():
            return self.stack[-1]
        return None

    def is_empty(self) -> bool:
        return len(self.stack) == 0

    def get_all(self) -> list[DeploymentVersion]:
        return list(reversed(self.stack))

    def history_size(self) -> int:
        return len(self.stack)