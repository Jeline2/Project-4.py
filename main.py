print("Enter a 3-digit number Separately")
a=input("Enter 1st number:")
b=input("Enter 2nd number:")
c=input("Enter 3rd number:")
d=input("Enter the full 3-digit number:")
power_a=int(a)**(3)
power_b=int(b)**(3)
power_c=int(c)**(3)
Sum=power_a+power_b+power_c
if Sum==int(d):
   print("Your number is an Armstrong number")
else:
   print("Your number is not an Armstrong number")
