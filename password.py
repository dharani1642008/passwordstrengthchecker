password = input("Enter password: ")
l = len(password)

if l<=8: 
   print("Not enough length!")
elif password.isalpha():
   print("Weak password! add numbers!")
elif password.isdigit():
   print("Weak password! add alphabets")
elif password.islower():
   print("Weak password! use uppercase")
elif password.isupper():
   print("Weak password! use lowercase")
elif password.isalnum():
   print("Weak password! use special charaters")
else:
   print("Strong password !")

   