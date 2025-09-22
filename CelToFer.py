a = int(input("Enter the scale number (1.Celcius/2.Ferhenheite): "))
if a == 1:
  c = int(input("Enter temp in celcius: "))
  f = (c * 9/5) + 32
  print("Temp in Fahrenheit is: ",f)
elif a == 2:
  f = int(input("Enter temp in Fahrenheit: "))
  c = (f - 32) * 5/9
  print("Temp in Celcius is: ",c)
else:
  print("Invalid input")

        