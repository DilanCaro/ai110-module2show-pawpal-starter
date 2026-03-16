from pawpal_system import Task, Pet


def test_mark_complete():
    task = Task("Feed", "09:00", "daily")
    task.mark_complete()
    assert task.completed


def test_add_task():
    pet = Pet("Buddy", "Dog", 4)
    pet.add_task(Task("Walk", "08:00", "daily"))
    assert len(pet.tasks) == 1