'''
Fizz Buzz Divisible Printer from 1 to 100

Created 1 July 2026
Maizy Stern
'''

## Fizz Buzz 3 & 5 divisible printer
for x in range(1,101):
  #iterate from 1 to 100 (inclusive), print number
  result = f"{x} "
  if x % 3 == 0:
    #if number % 3 = 0, print fizz
    result += "fizz"
  if x % 5 == 0:
    #if number % 5 = 0, print buzz
    result += "buzz"
  print(result)
