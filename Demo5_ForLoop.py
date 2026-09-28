todos = []
while True:
    user_action = input("Type Add, Show, or Exit: ")
    match user_action:
        case "Add":
            todo = input("Enter todo: ")
            todos.append(todo)
        case "Show":
            for item in todos:
                print(item)
        case "Exit":
            break

    print("Current todos:", todos)