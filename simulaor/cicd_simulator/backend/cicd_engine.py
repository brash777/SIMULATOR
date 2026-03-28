class CICDEngine:
    def __init__(self):
        from .agent import AgentPool
        from .job_queue import JobQueue
        from .deployment_stack import DeploymentStack
        from .log_manager import LogManager
        from .pipeline import PipelineLinkedList

        self.agent_pool = AgentPool()
        self.job_queue = JobQueue()
        self.deployment_stack = DeploymentStack()
        self.log_manager = LogManager()
        self.pipeline = PipelineLinkedList()
        self.active_jobs = {}

    def submit_job(self, developer, repo, branch):
        from .job import Job
        import uuid
        from datetime import datetime

        job_id = str(uuid.uuid4())
        job = Job(job_id=job_id, developer=developer, repo=repo, branch=branch, created_at=datetime.now(), status="queued")
        self.job_queue.enqueue(job)
        self.log_manager.add_log("INFO", "Job Submission", f"Job {job_id} submitted by {developer}.")
        return job

    def process_next_job(self):
        if self.job_queue.is_empty():
            return None
        
        agent = self.agent_pool.get_available_agent()
        if agent is None:
            return {"error": "No agents available"}
        
        job = self.job_queue.dequeue()
        agent.assign_job(job)
        self.log_manager.add_log("INFO", "Job Processing", f"Job {job.job_id} assigned to agent {agent.name}.")
        
        self.pipeline.reset()
        success = self.pipeline.run_pipeline(self.log_manager, self.deployment_stack)
        
        if success:
            job.status = "success"
            version = self.generate_version()
            self.deployment_stack.push(version)
            self.log_manager.add_log("SUCCESS", "Deployment", f"Job {job.job_id} deployed as version {version.version}.")
        else:
            job.status = "failed"
            self.log_manager.add_log("ERROR", "Deployment", f"Job {job.job_id} failed during pipeline execution.")
        
        agent.release()
        return {
            "job": job,
            "stages": self.pipeline.get_stages_as_list(),
            "final_status": job.status
        }

    def emergency_rollback(self):
        version = self.deployment_stack.pop()
        if version:
            self.log_manager.add_log("WARNING", "Rollback", f"Rolled back to version {version.version}.")
            return version
        return None

    def get_dashboard_data(self):
        return {
            "agents": self.agent_pool.get_status_summary(),
            "job_queue": self.job_queue.get_all(),
            "deployment_stack": self.deployment_stack.get_all(),
            "logs": self.log_manager.get_all_logs()
        }

    def generate_version(self):
        import random
        major = 1
        minor = random.randint(0, 9)
        patch = random.randint(0, 99)
        version = f"v{major}.{minor}.{patch}"
        from .deployment_stack import DeploymentVersion
        return DeploymentVersion(version=version, deployed_at=datetime.now(), deployed_by="system", description="Automated deployment")