secret_number = 17
guess = 0
print("Guess a number, if your number is correct you win, if it is not then the game will restart! ")
while guess != secret_number:
    guess = int(input("Enter your guess: "))
    if guess < secret_number:
        print ("Too Low!! Guess again!")
    elif guess > secret_number:
        print("Too High!! Guess again!") 
    else:
        print("YOU WIN!!!!")



