print('Welcome to the student grade calculator!')

name = input("Enter you name: ")
marks = int(input("How much did you get out of 100?: "))

if marks <= 30:
        print(name, "You have unfortunately failed!")

elif marks >= 90:
        print("You got an A* !")

elif marks >= 80:
        print(name, "You got an A!")

elif marks >= 70:
        print(name,"You got a B!")

elif marks >= 60:
        print(name, "You got a C!")

elif marks >= 50:
        print(name, "You got a D!")

elif marks >= 40:
        print(name, "You got an E!")

        
        
