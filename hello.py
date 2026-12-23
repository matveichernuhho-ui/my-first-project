def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to my first GitHub project."


if __name__ == "__main__":
    user_name = input("What is your name? ")
    print(greet(user_name))
