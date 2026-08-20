secret = 20 
guess = 0
while guess != secret :
    guess = int(input("Guess the number: "))

    if guess < secret :
        print("TOO LOW!")
    else :
        print("TOO HIGH!")
print("CONGRATS CORRECT GUESS!!")