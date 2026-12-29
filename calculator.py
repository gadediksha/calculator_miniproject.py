def calculator():
    def add(a,b):
      return a+b

    def sub(a,b):
      return a-b
    def multi(a,b):
      return a*b
 
    def div(a,b):
      return a/b

    while True:
      print("\n--------------Calculator-----------------\n")
      print("\n 1.Add 2.Sub 3.Multi 4.Div 5.Exit")
      ch = int(input("Enter your choice:"))
      if ch == 5:
         print("Exit Calculator...")
         break
      elif ch == 3:
         a = float(input("Enter first number:"))
         b = float(input("Enter second number:"))
         print("Result :",multi(a,b))
         continue
          
      a = int(input("Enter first number:"))
      b = int(input("Enter second number:"))
      if ch == 1:
         print("Result :",add(a,b))

      elif ch == 2:
         print("Result :",sub(a,b))

      elif ch == 4:
         if b==0:
             print("invaild for zero..")
         else:
             print("Result :",div(a,b))

      else:
          print("Invaild calculater..")
         
calculator()    
