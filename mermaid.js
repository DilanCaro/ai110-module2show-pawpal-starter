classDiagram
    class Owner {
        -name: str
        -pets: list[Pet]
        +add_pet(pet: Pet): None
        +get_pet(name: str): Pet | None
        +get_all_tasks(): list[Task]
    }

    class Pet {
        -name: str
        -species: str
        -age: int
        -tasks: list[Task]
        +add_task(task: Task): None
        +remove_task(task_description: str): bool
        +get_tasks(): list[Task]
    }

    class Task {
        -description: str
        -time: str
        -frequency: str
        -completed: bool
        +mark_complete(): None
        +reset(): None
    }

    class Scheduler {
        -owner: Owner
        +get_todays_schedule(): list[Task]
        +sort_tasks_by_time(tasks: list[Task]): list[Task]
        +detect_conflicts(tasks: list[Task]): list[str]
    }

    Owner "1" --> "*" Pet : owns
    Pet "1" --> "*" Task : has
    Scheduler --> Owner : manages