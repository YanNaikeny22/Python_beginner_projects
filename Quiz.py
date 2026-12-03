print("Welcome to Yaan's quiz")
score = 0

print()

print("What is the capital of France?")
print("A = Lisbon")
print("B = Paris")
print("C = London")
print("D = Prague")

while True:

    capital = input("Choose a correct answer (A, B, C, D): ")

    if capital == "B":
            print("It is the correct answer!")
            score += 1
            print()
            break

    else:
            print("Incorrect answer!")


print("What is the biggest ocean?")
print("A = Pacific Ocean")
print("B = Indian Ocean")
print("C = Atlantic Ocean")
print("D = Antartic ocean")

while True:
    
        Ocean = input("Choose a correct answer (A, B, C, D): ")

        if Ocean == "A":
           print("It is the correct answer!")
           score += 1
           print()
           break
        
        else:
           print("Incorrect answer")


print("Who is the Champions League all time top goal scorer?")  
print("A = Lionel Messi")
print("B = Zlatan Ibrahimovic")
print("C = Pele")
print("D = Cristiano Ronaldo")

while True:
    
       CL = input("Choose a correct answer (A, B, C, D): ")

       if CL == "D":
          print("It is the correct answer!")
          score += 1
          print()
          break

       else:
          print("Incorrect answer")


print("Where is Mauritius island found?")
print("A = Near Africa")
print("B = Near America")
print("C = Next to India")
print("D = Next to UK")

while True:
    
    MRU = input("Choose a correct answer (A, B, C, D): ")

    if MRU == "A":
        print("This is the correct answer!")
        score += 1
        print()
        break

    else:
         print("Incorrect answer")


print("Your final score is", score, "/4")



          
        





    

    
        
    
