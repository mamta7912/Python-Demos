user_prompt = "Enter todo: "
todos = []
while True:
    todo = input(user_prompt)
    if todo == "exit":
        break
    todos.append(todo)
    print(todos)
