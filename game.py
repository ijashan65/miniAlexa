import random

def play_guessing_game():
    print("\n --- Number Guessing Game ---")
    print("I have selected a number Between 1 and 20.")
    print("you have 5 attempts to guess it!")

    secret_number = random.randint(1,20)
    attempt = 5

    while attempt > 0: 
        try: 
            guess = int(input("enter your number : "))

            if guess < secret_number:
                print("Mini Alexa : Try a higher nuumber!")
            elif guess == secret_number: 
                break
            else: 
                print("Mini Alexa : Try a lower number!")

            attempt -= 1
            print(f"attempts remainin : {attempt}")

        except ValueError : 
            print("Mini Alexa : Please Enter a valid whole number.")

    print(f"Game Over ! The correct number was {secret_number}.")