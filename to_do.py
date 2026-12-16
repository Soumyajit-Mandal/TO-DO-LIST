
import streamlit as st

st.title("My To-Do List📋")

# Initialize tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add a new task
task = st.text_input("Enter your task:")

if st.button("Add Task"):
    if task:
        st.session_state.tasks.append({
            "task": task,
            "completed": False
        })
        st.success("Task added successfully!")
    else:
        st.warning("Please enter a task.")

# Display tasks
st.subheader("My Tasks")

for i, item in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([4, 1])

    with col1:
        completed = st.checkbox(
            item["task"],
            value=item["completed"],
            key=f"task_{i}"
        )
        item["completed"] = completed

    with col2:
        if st.button("Delete", key=f"delete_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

# Task statistics
total = len(st.session_state.tasks)
completed = sum(item["completed"] for item in st.session_state.tasks)
pending = total - completed

st.divider()

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Completed", completed)
col3.metric("Pending", pending)
