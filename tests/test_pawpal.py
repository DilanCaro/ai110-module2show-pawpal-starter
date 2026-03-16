from datetime import date, timedelta
from pawpal_system import Owner, Pet, Task, Scheduler


def test_mark_complete_changes_status():
    task = Task("Feed", "08:00", "Daily")
    task.mark_complete()
    assert task.completed is True


def test_add_task_increases_pet_task_count():
    pet = Pet("Luna", "Dog", 3)
    assert len(pet.tasks) == 0

    pet.add_task(Task("Walk", "09:00", "Daily"))
    assert len(pet.tasks) == 1


def test_sort_tasks_by_time():
    owner = Owner("Dilan")
    pet = Pet("Luna", "Dog", 3)
    owner.add_pet(pet)

    task1 = Task("Walk", "10:00", "Daily")
    task2 = Task("Feed", "07:30", "Daily")
    task3 = Task("Medicine", "08:15", "Daily")

    pet.add_task(task1)
    pet.add_task(task2)
    pet.add_task(task3)

    scheduler = Scheduler(owner)
    sorted_tasks = scheduler.sort_tasks_by_time(owner.get_all_tasks())

    assert [task.description for task in sorted_tasks] == [
        "Feed",
        "Medicine",
        "Walk",
    ]


def test_conflict_detection_flags_duplicate_times():
    owner = Owner("Dilan")
    pet = Pet("Luna", "Dog", 3)
    owner.add_pet(pet)

    pet.add_task(Task("Walk", "08:00", "Daily"))
    pet.add_task(Task("Medicine", "08:00", "Weekly"))

    scheduler = Scheduler(owner)
    warnings = scheduler.detect_conflicts(owner.get_all_tasks())

    assert len(warnings) == 1
    assert "08:00" in warnings[0]


def test_daily_recurrence_creates_new_task_for_next_day():
    owner = Owner("Dilan")
    pet = Pet("Luna", "Dog", 3)
    owner.add_pet(pet)

    original_task = Task(
        "Walk",
        "08:00",
        "Daily",
        due_date=date.today()
    )
    pet.add_task(original_task)

    scheduler = Scheduler(owner)
    result = scheduler.mark_task_complete("Luna", "Walk")

    assert result is True
    assert original_task.completed is True
    assert len(pet.tasks) == 2

    new_task = pet.tasks[1]
    assert new_task.description == "Walk"
    assert new_task.completed is False
    assert new_task.due_date == date.today() + timedelta(days=1)