print(bool(0))            # prediction: False
print(bool(1))            # prediction: True
print(bool(-1))           # prediction: True
print(bool(""))           # prediction: False
print(bool(" "))          # prediction: True
print(bool("False"))      # prediction: True
print(bool([]))           # prediction: False
print(bool([0]))          # prediction: True
print(bool({}))           # prediction: False
print(bool(None))         # prediction: False

print(bool("0"))          # prediction: True
print(bool(0.0))          # prediction: False
print(bool(-0.0))         # prediction: False
print(bool(()))           # prediction: False
print(bool((0,)))         # prediction: True
print(bool([[]]))         # prediction: True
print(bool([""]))         # prediction: True
print(bool(" ".strip()))  # prediction: False