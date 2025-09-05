
name = "Jovedel"
age = 21
isLikePython = True

print(f"My name is {name}, {age} years old, and {isLikePython} that i like Python")

try:
  age = int(input("Enter your age:" ))
  make_string = str(age)
  if isinstance(make_string, str): # isinstance built-in function in python 
    print("Invalid your age is string")
  else:
    print("Valid your is a integer")
except ValueError:
  print("Invalid input")

raw_like = input("Do you like Python? (y/n)" ).strip().lower()
result = raw_like in {"y", "Yes"}
print(result)

def ask_int(prompt: str) -> int:
  while True:
    try:
      return int(input(prompt))
    except ValueError:
      print("Please enter a valid number")

def ask_bool(prompt: str) -> bool:
  while True:
    ans = input(prompt).strip().lower()
    if ans in {"y", "yes"}: return True
    if ans in {"n", "no"}: return False
    print("Type y/yes or n/no")

name = input("Name: ").strip().title()
age = ask_int("Age: ")
likes = ask_bool("Do you like Python (y/n): ")

msg = f"My name is {name}. I am {age} years old. I {'do' if likes else "\"do not\""} like Python."
print(msg)