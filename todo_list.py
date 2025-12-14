tasks = []
while True:
    task = input("Enter a task (or 'done'): ")
    if task.lower() == "done":
        break
    tasks.append(task)
print("Your tasks:")
for t in tasks:
    print("-", t)
