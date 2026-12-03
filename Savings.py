print("===Savings Tracker===")

Goal = int(input("What is you savings goal?: "))
Money_RN = int(input("How much money do you have right now?: "))


while True:

        Money_add = int(input("How much money would you like to add?: "))

        Money_RN = Money_RN + Money_add
        print("You now have", Money_RN)


        Money_needed = Goal - Money_RN
        print("Money needed to reach your goal is", Money_needed)

        if Money_RN > Goal:
          print("You have surpassed your goal")

        elif Money_RN < Goal:
          print("You need", Money_needed,"to achieve your goal")

        elif Money_RN == Goal:
          print("Congrats!, You have achieved your goal")

          break

        

    
        
        
