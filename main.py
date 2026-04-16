# def summation(a, b):
#   print(a + b)

# def isGreaterThan(a, b):
#   if (a > b):
#     print("First number is greater")
#   else:
#     print("Second number is greater")

# a = 45
# b = 34



# isGreaterThan(a, b)
# summation(a, b)

# def evenOrOdd(number):
#   if (number % 2 == 0):
#     return f"{number} is even"
#   else:
#     return f"{number} is odd"

# print(evenOrOdd(40))

def average(*num):
  print(num)
  sum = 0
  for i in num:
    sum = sum + i
  average = sum / len(num)
  print(f"Average is {average}")

average(28, 5)