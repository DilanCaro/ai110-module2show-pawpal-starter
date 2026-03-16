from pawpal_system import Owner, Pet, Task, Scheduler


def print_schedule(owner: Owner, scheduler: Scheduler) -> None:
    print(f"\n=== {owner.name}'s PawPal+ Schedule ===")

    tasks = scheduler.get_todays_schedule()
    sorted_tasks = scheduler.sort_tasks_by_time(tasks)

    for pet in owner.pets:
        print(f"\n{pet.name} ({pet.species}, age {pet.age})")
        pet_tasks = [task for task in sorted_tasks if task in pet.tasks]

        if not pet_tasks:
            print("  No tasks for today.")
            continue

        for task in pet_tasks:
            status = "Done" if task.completed else "Pending"
            print(
                f"  - {task.time} | {task.description} "
                f"| {task.frequency} | {status}"
            )

    warnings = scheduler.detect_conflicts(sorted_tasks)
    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"  * {warning}")


def main() -> None:
    # Create owner
    owner = Owner("Dilan")

    # Create pets
    luna = Pet("Luna", "Dog", 3)
    milo = Pet("Milo", "Cat", 5)

    # Add pets to owner
    owner.add_pet(luna)
    owner.add_pet(milo)

    # Create tasks
    task1 = Task("Morning walk", "08:00", "Daily")
    task2 = Task("Breakfast", "07:30", "Daily")
    task3 = Task("Medication", "08:00", "Weekly")
    task4 = Task("Vet appointment", "14:00", "Once")

    # Add tasks to pets
    luna.add_task(task1)
    luna.add_task(task2)
    milo.add_task(task3)
    milo.add_task(task4)

    # Create scheduler
    scheduler = Scheduler(owner)

    # Show all tasks
    print_schedule(owner, scheduler)

    # Test filtering
    print("\n=== Pending Tasks Only ===")
    pending_tasks = scheduler.filter_tasks(
        scheduler.get_todays_schedule(),
        completed=False
    )
    for task in scheduler.sort_tasks_by_time(pending_tasks):
        print(f"- {task.time} | {task.description}")

    # Test recurring logic
    print("\n=== Marking Luna's Morning walk complete ===")
    scheduler.mark_task_complete("Luna", "Morning walk")

    print_schedule(owner, scheduler)


if __name__ == "__main__":
    main()