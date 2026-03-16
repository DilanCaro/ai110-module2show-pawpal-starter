import streamlit as st
from pawpal_system import Owner, Pet, Task, Scheduler


st.title("PawPal+")

# Prevent the "state reset" bug:
# only create the Owner once, then keep it in session_state.
if "owner" not in st.session_state:
    st.session_state.owner = Owner("Dilan")

if "scheduler" not in st.session_state:
    st.session_state.scheduler = Scheduler(st.session_state.owner)

owner = st.session_state.owner
scheduler = st.session_state.scheduler

st.header("Add a Pet")
with st.form("add_pet_form"):
    pet_name = st.text_input("Pet name")
    species = st.text_input("Species")
    age = st.number_input("Age", min_value=0, step=1)
    add_pet_submitted = st.form_submit_button("Add Pet")

    if add_pet_submitted:
        if pet_name.strip() and species.strip():
            new_pet = Pet(pet_name.strip(), species.strip(), int(age))
            owner.add_pet(new_pet)
            st.success(f"{pet_name} added successfully.")
        else:
            st.warning("Please enter both pet name and species.")

st.header("Schedule a Task")
pet_names = [pet.name for pet in owner.pets]

if pet_names:
    with st.form("add_task_form"):
        selected_pet_name = st.selectbox("Select pet", pet_names)
        description = st.text_input("Task description")
        time = st.text_input("Time (HH:MM)", placeholder="08:00")
        frequency = st.selectbox("Frequency", ["Once", "Daily", "Weekly"])
        add_task_submitted = st.form_submit_button("Add Task")

        if add_task_submitted:
            pet = owner.get_pet(selected_pet_name)
            if pet and description.strip() and time.strip():
                pet.add_task(Task(description.strip(), time.strip(), frequency))
                st.success(f"Task added for {selected_pet_name}.")
            else:
                st.warning("Please fill out all task fields.")
else:
    st.info("Add a pet first before scheduling a task.")

st.header("Today's Schedule")
tasks = scheduler.sort_tasks_by_time(scheduler.get_todays_schedule())

if tasks:
    for pet in owner.pets:
        pet_tasks = [task for task in tasks if task in pet.tasks]
        if pet_tasks:
            st.subheader(f"{pet.name} ({pet.species})")
            for task in pet_tasks:
                status = "Done" if task.completed else "Pending"
                st.write(
                    f"{task.time} | {task.description} | "
                    f"{task.frequency} | {status}"
                )

    warnings = scheduler.detect_conflicts(tasks)
    for warning in warnings:
        st.warning(warning)
else:
    st.write("No tasks scheduled yet.")