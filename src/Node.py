class Node:
    def __init__(self, mission_name: str, destination: str, crew_size: int, status: str = "scheduled") -> None:
        self.mission_name: str       = mission_name
        self.destination: str        = destination
        self.crew_size: int          = crew_size
        self.status: str             = status
        self.next: "Node | None"     = None

    def __repr__(self) -> str:
        return (
            f"Node(mission='{self.mission_name}', "
            f"dest='{self.destination}', "
            f"crew={self.crew_size}, "
            f"status='{self.status}', "
            f"next={self.next.mission_name if self.next else None})"
        )