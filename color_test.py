from colorama import Fore, Style
""" color = input("What is your favourite color? ").lower()

if color == "red":
    print("You are energetic and confident.")
elif color == "blue":
    print("You are calm and thoughtful.")
elif color == "green":
    print("You are balanced and patient.")
elif color == "yellow":
    print("You are optimistic and creative.")
else:
    print("You are a magical unicorn.") """

color = input("What is your favourite color? ").lower()

match color:
    case "red":
        print(Fore.RED + "You are energetic and confident.")
    case "blue":
        print(Fore.BLUE + "You are calm and thoughtful.")
    case "green":
        print(Fore.GREEN + "You are balanced and patient.")
    case "yellow":
        print(Fore.YELLOW + "You are optimistic and creative.")
    case _:
        print(Fore.LIGHTCYAN_EX + "You are a magical unicorn.")