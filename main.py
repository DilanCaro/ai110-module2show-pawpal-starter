from pawpal_system import Owner, Pet, Task, Scheduler


owner = Owner("Alice")

dog = Pet("Buddy", "Dog", 4)
cat = Pet("Milo", "Cat", 2)

owner.add_pet(dog)
owner.add_pet(cat)


dog.add_task(Task("Morning Walk", "08:00", "daily"))
dog.add_task(Task("Feed", "09:00", "daily"))

cat.add_task(Task("Vet Visit", "09:00", "once"))


scheduler = Scheduler(owner)

tasks = scheduler.get_todays_schedule()
tasks = scheduler.sort_tasks_by_time(tasks)

print("\nToday's Schedule\n")

for t in tasks:
    status = "✓" if t.completed else "✗"
    print(f"{t.time} - {t.description} [{status}]")


conflicts = scheduler.detect_conflicts(tasks)

if conflicts:
    print("\nWarnings:")
    for c in conflicts:
        print(c)