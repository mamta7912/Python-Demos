todos = []
while True:
    user_action = input("Type Add, Show, or Exit: ")
    match user_action:
        case "Add":
            todo = input("Enter todo: ")
            todos.append(todo)
        case "Show":
            print(todos)
        case "Exit":
            break   