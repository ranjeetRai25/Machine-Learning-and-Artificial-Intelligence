
color = input("enter color: ")

match color:
    case ("Green"):
        print("Go")
    case "Yellow":
        print("Look")
    case "Red":
        print("wait")
    case _:
        print("wrong input")