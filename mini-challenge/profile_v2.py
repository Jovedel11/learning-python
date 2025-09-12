def user_name(prompt: str):
    while True:
        name = input(prompt).strip().title()
        if name:
            return name
    print("Please Enter your real name")


def user_age(prompt: str) -> int:
    while True:
        try:
            age = int(input(prompt))
            if age > 0:
                return age
            print("Please enter a valid age")
        except ValueError:
            print("Please enter a valid number")


def user_likes(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Input y/yes or n/no")


name = user_name("Enter your name: ")
age = user_age("Enter your age: ")
likes = user_likes("Do you likes Python? (y/n): ")

message = f"My name is {name} and I am {age} years old. I {'do' if likes else "\"do not\""} like Python."
print(message)
