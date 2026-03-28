class Agent:
    def __init__(self, agent_id: int, name: str):
        self.agent_id = agent_id
        self.name = name
        self.status = "idle"

    def assign_job(self, job):
        self.status = "busy"

    def release(self):
        self.status = "idle"

    def __repr__(self):
        return f"Agent(id={self.agent_id}, name={self.name}, status={self.status})"


class AgentPool:
    def __init__(self):
        self.agents = [
            Agent(1, "Ubuntu-1"),
            Agent(2, "Windows-1"),
            Agent(3, "macOS-1"),
            Agent(4, "Alpine-1"),
        ]

    def get_available_agent(self) -> Agent | None:
        for agent in self.agents:
            if agent.status == "idle":
                return agent
        return None

    def release_agent(self, agent_id: int):
        for agent in self.agents:
            if agent.agent_id == agent_id:
                agent.release()
                break

    def get_all_agents(self) -> list[Agent]:
        return self.agents

    def get_status_summary(self) -> dict:
        summary = {"idle": 0, "busy": 0}
        for agent in self.agents:
            if agent.status == "idle":
                summary["idle"] += 1
            else:
                summary["busy"] += 1
        return summary