class PipelineStageNode:
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.status = "pending"
        self.next = None

    def execute(self, log_manager):
        import random
        import datetime
        
        self.status = "running"
        success = random.random() < 0.85  # 85% success rate
        log_level = "SUCCESS" if success else "ERROR"
        message = f"{self.name} executed successfully." if success else f"{self.name} failed."
        
        log_manager.add_log(log_level, self.name, message)
        self.status = "success" if success else "failed"
        return success


class PipelineLinkedList:
    def __init__(self):
        self.head = None
        self._initialize_stages()

    def _initialize_stages(self):
        stages = [
            ("Checkout", "Clone repository"),
            ("Install Dependencies", "Install packages"),
            ("Linter", "Code quality check"),
            ("Unit Tests", "Run test suite"),
            ("Deploy", "Push to production")
        ]
        for name, description in stages:
            self.add_stage(name, description)

    def add_stage(self, name: str, description: str):
        new_stage = PipelineStageNode(name, description)
        if not self.head:
            self.head = new_stage
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_stage

    def run_pipeline(self, log_manager, deployment_stack):
        current = self.head
        while current:
            if not current.execute(log_manager):
                return False
            if current.name == "Deploy":
                import random
                major = 1
                minor = random.randint(0, 9)
                patch = random.randint(0, 99)
                version = f"v{major}.{minor}.{patch}"
                deployment_stack.push(DeploymentVersion(version, datetime.datetime.now(), "System", "Automated deployment"))
            current = current.next
        return True

    def reset(self):
        current = self.head
        while current:
            current.status = "pending"
            current = current.next

    def get_stages_as_list(self):
        stages = []
        current = self.head
        while current:
            stages.append(current)
            current = current.next
        return stages