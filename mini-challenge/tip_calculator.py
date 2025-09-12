
def user_bill(prompt: str) -> float:
  while True:
    try:
      return float(input(prompt))
    except ValueError:
      print("Input a valid bill. (ex. 100.00, 100.2)")

def user_tip(prompt: str) -> int:
  while True:
    try:
      return int(input(prompt))
    except ValueError:
      print("Input a valid tip. (ex. 20)")

def num_people(prompt: str) -> int:
  while True:
    try:
      people = int(input(prompt))
      if people < 1:
        print("Number of people must be at least 1")
        continue
      return people
    except ValueError:
      print("Input a valid number of people.")

bill = user_bill("Enter your bills: ")
tip = user_tip("Enter your tip: ")
people = num_people("Enter number of people: ")

tip_amount = bill * (tip / 100)
total_bill = bill + tip_amount
per_person = total_bill / people

amount = round(per_person, 2)
print(f"per-person amount is {amount:.2f}")
