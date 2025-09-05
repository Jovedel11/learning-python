print("Hello")           # print text
len([1,2,3])             # length of a list → 3
type("hi")               # type → <class 'str'>
int("123")               # convert string to int → 123
str(123)                 # convert int to string → "123"
float("3.14")            # convert string to float → 3.14
round(3.14159, 2)        # round → 3.14
abs(-5)                  # absolute value → 5
sum([1,2,3])             # sum of list → 6
max(4, 7, 2)             # maximum → 7
min(4, 7, 2)             # minimum → 2
sorted([3,1,2])          # sorted list → [1,2,3]
isinstance(123, int)     # check type → True

#--------------------------------------------
text = "hello world"

text.upper()        # "HELLO WORLD"
text.lower()        # "hello world"
text.capitalize()   # "Hello world"
text.title()        # "Hello World"
text.strip()        # remove spaces → "hello world"
text.replace("world", "Python")  # "hello Python"
text.split()        # ["hello", "world"]
text.isdigit()      # False (kasi hindi lahat numbers)
"123".isdigit()     # True
",".join(["a","b","c"])  # "a,b,c"
nums = [1, 2, 3]
nums.append(4)    # [1, 2, 3, 4]
nums.insert(1, 10) # [1, 10, 2, 3, 4]
nums.remove(2)    # [1, 10, 3, 4]
nums.pop()        # [1, 10, 3] (pop removes last item)
nums.sort()       # [1, 3, 10]
nums.reverse()    # [10, 3, 1]

#--------------------------------------------
person = {"name": "Ana", "age": 20}

person.keys()       # dict_keys(['name', 'age'])
person.values()     # dict_values(['Ana', 20])
person.items()      # dict_items([('name', 'Ana'), ('age', 20)])
person.get("name")  # "Ana"
person.update({"age": 21})   # update value → {"name": "Ana", "age": 21}
person.pop("age")   # remove "age"
person.clear()      # remove all → {}
s = {1, 2, 3}
s.add(4)           # {1,2,3,4}
s.remove(2)        # {1,3,4}
s.union({5,6})     # {1,3,4,5,6}
s.intersection({3,4,5})  # {3,4}


# python built in language -------------------
#Identity operator → chine-check kung parehong object sa memory.
a = [1,2,3]
b = a
print(a is b)  # True (pareho sila ng reference) but hindi same ng value o laman instead use ==
print(a == b)  # True (pareho ang laman) same value
# == → value comparison (pareho ba ang laman).
# is → identity comparison (pareho ba sila ng memory address/object reference).

# Membership operator → chine-check kung element ay nasa loob ng iterable.
text = "hello"
print("h" in text)   # True
print("z" in text)   # False

nums = [1,2,3]
print(2 in nums)     # True

# Logical NOT.
x = True
print(not x)   # False

# Logical Operators
age = 20
print(age > 10 and age < 30) # True
print(age < 18 or age > 25) # False