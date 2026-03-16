from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Task:
    description: str
    time: str
    frequency: str
    completed: bool = False

    def mark_complete(self) -> None:
        """Mark the task as completed."""
        self.completed = True

    def reset(self) -> None:
        """Reset the task to incomplete."""
        self.completed = False


@dataclass
class Pet:
    name: str
    species: str
    age: int
    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task) -> None:
        """Add a task to this pet."""
        self.tasks.append(task)

    def remove_task(self, task_description: str) -> bool:
        """Remove a task by description. Return True if removed."""
        for task in self.tasks:
            if task.description == task_description:
                self.tasks.remove(task)
                return True
        return False

    def get_tasks(self) -> List[Task]:
        """Return all tasks for this pet."""
        return self.tasks


@dataclass
class Owner:
    name: str
    pets: List[Pet] = field(default_factory=list)

    def add_pet(self, pet: Pet) -> None:
        """Add a pet to the owner's list."""
        self.pets.append(pet)

    def get_pet(self, name: str) -> Optional[Pet]:
        """Return a pet by name, or None if not found."""
        for pet in self.pets:
            if pet.name == name:
                return pet
        return None

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks across all pets."""
        all_tasks = []
        for pet in self.pets:
            all_tasks.extend(pet.get_tasks())
        return all_tasks


class Scheduler:
    def __init__(self, owner: Owner) -> None:
        self.owner = owner

    def get_todays_schedule(self) -> List[Task]:
        """Get all tasks for today."""
        return self.owner.get_all_tasks()

    def sort_tasks_by_time(self, tasks: List[Task]) -> List[Task]:
        """Return tasks sorted by time."""
        return sorted(tasks, key=lambda task: task.time)

    def detect_conflicts(self, tasks: List[Task]) -> List[str]:
        """Return warning messages for tasks with conflicting times."""
        warnings = []
        seen = {}

        for task in tasks:
            if task.time in seen:
                warnings.append(
                    f"Conflict: '{task.description}' and '{seen[task.time].description}' are scheduled at {task.time}"
                )
            else:
                seen[task.time] = task

        return warnings