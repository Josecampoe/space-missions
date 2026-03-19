from Node import Node


class LinkedList:

    def __init__(self) -> None:
        self.head: Node | None = None

    def append(self, mission_name: str, destination: str, crew_size: int, status: str = "scheduled") -> None:
        new_node = Node(mission_name, destination, crew_size, status)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def prepend(self, mission_name: str, destination: str, crew_size: int, status: str = "scheduled") -> None:
        new_node      = Node(mission_name, destination, crew_size, status)
        new_node.next = self.head
        self.head     = new_node

    def delete(self, mission_name: str) -> bool:
        if self.head is None:
            return False
        if self.head.mission_name == mission_name:
            self.head = self.head.next
            return True
        previous = self.head
        current  = self.head.next
        while current is not None:
            if current.mission_name == mission_name:
                previous.next = current.next
                return True
            previous = current
            current  = current.next
        return False

    def search(self, mission_name: str) -> "Node | None":
        current = self.head
        while current is not None:
            if current.mission_name == mission_name:
                return current
            current = current.next
        return None

    def update_status(self, mission_name: str, new_status: str) -> bool:
        node = self.search(mission_name)
        if node is not None:
            node.status = new_status
            return True
        return False

    def size(self) -> int:
        count   = 0
        current = self.head
        while current is not None:
            count   = count + 1
            current = current.next
        return count

    def is_empty(self) -> bool:
        return self.head is None

    def display(self) -> None:
        if self.is_empty():
            print("Queue vacío.")
            return
        current  = self.head
        position = 1
        while current is not None:
            next_name = current.next.mission_name if current.next else "None"
            print(f"[{position}] {current.mission_name} | dest: {current.destination} | crew: {current.crew_size} | status: {current.status} | next → {next_name}")
            position = position + 1
            current  = current.next

    def to_dict_list(self) -> list:
        result   = []
        current  = self.head
        position = 1
        while current is not None:
            result = result + [{
                "position":     position,
                "mission_name": current.mission_name,
                "destination":  current.destination,
                "crew_size":    current.crew_size,
                "status":       current.status,
                "next_name":    current.next.mission_name if current.next else None,
            }]
            position = position + 1
            current  = current.next
        return result