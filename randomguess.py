import random

def guess_number():
    return random.randint(1,20)
number = guess_number()  
tries = 0

print ("The computer has guessed a number between 1 and 20")
while True:
    guess = input("Enter a number").strip()
    if not guess.isdigit():
        print("Invalid input! Enter a number")
        continue

    guess = int(guess)
    tries += 1
    if guess > number:
        print("The number you guessed is too great!!")
    elif guess < number:
        print("The number you guessed is too low!!")
    else:
        print("CONGRATULATIONS!! You have guessed the number!")
        

    





