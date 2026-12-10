print("================================")
print("  Smart Expense Tracker")
print("==========================")
expenses = []
while True:
          print("\n1.Add expense")
          print("\n2.view expense")
          print("\n3. total expense")
          print("\n4.exit")
          choice = input("Enter your choice:")
          if choice == "1":
                  name=input("Enter expense name:")
                  amount=float(input("Enter amount:"))
                  category=input("Enter category:")
                  expense = {"name":name,"amount":amount,"category":category}
                  expenses.append(expense)
                  print("expense added sucessfully")
          elif choice == "2":
                  print("\nyour expense")
                  for expense in expenses:
                          print("name:",expense["name"])
                          print("amount: Rs.",expense["amount"])
                          print("category:",expense["category"])
          elif choice == "3":
                  total = 0
                  for expense in expenses:
                    total = total + expense["amount"]
                    print("total expenses: Rs.",total)
          elif choice == "4":
                 print("thank you for using this:")
                 break
          else:
                 print("invalid choice try again")





          