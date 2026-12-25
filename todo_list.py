# Basic To-Do List Assignment

# Start with a list of tasks
tasks = ["Buy groceries", "Finish homework", "Clean room"]
print("Starting tasks:", tasks)

# 1. Indexing starts at 0; negative indexes count from the end
print("First task (index 0):", tasks[0])
print("Last task (index -1):", tasks[-1])

# 2. Slicing [start:stop] excludes the stop value (same rule as range())
print("First two tasks (tasks[0:2]):", tasks[0:2])

# 3. append() adds a task to the end (changes the list in place)
tasks.append("Call mom")
print("After append('Call mom'):", tasks)

# 4. insert() adds a task at a specific index (changes the list in place)
tasks.insert(1, "Pay bills")
print("After insert(1, 'Pay bills'):", tasks)

# 5. remove() removes a task by its value (changes the list in place)
tasks.remove("Clean room")
print("After remove('Clean room'):", tasks)

# 6. pop() removes and returns a task by index (changes the list in place)
done_task = tasks.pop(0)
print("Completed task with pop(0):", done_task)
print("Tasks left after pop(0):", tasks)

# 7. sort() sorts the list alphabetically (changes the list in place)
tasks.sort()
print("After sort():", tasks)

# 8. reverse() flips the order of the list (changes the list in place)
tasks.reverse()
print("After reverse():", tasks)
