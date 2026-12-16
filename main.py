from greetings import get_user_name,built_getting
from dateTime_utils import get_current_date,get_current_time 
from calculator import calculate
from content import *
from game import *
from ai_concept import recommend_activity
from preception import demonstrate_preception
from menu import menu_list

def main():
    print("================")
    print("-Welcome ALexa-")
    print("================")

    name = get_user_name()

    message = built_getting(name)

    print(message)

    print("Type 'help' to see what you can you do.")
    question = input(f"\n {name} : ").lower().strip()
    if question == "help":
        menu_list()
    else:
        print("Enter valid option....")

   

    while True:
        command = input(f"\n {name} : ").lower().strip()
        date = get_current_date()
        time = get_current_time()
        if command == "date":
            
            print(f"Mini Alexa: Today's date is {date}")

        elif command == "time":
            
            print(f"Mini Alexa : current Time is {time}")

        elif command == "both":
            print(f"Mini ALexa : current date {date} & time {time}")

        elif command == "calculate" :
            calculate()
        elif command == "quote":
            print(f"Mini Alexa : {get_random_quote()}")
        elif command == "joke":
            print(f"Mini ALexa : {get_random_joke()}")
        elif command == "fact":
            print(f"Mini alexa : {get_random_fact()}")
        elif command == "game":
            play_guessing_game()
        elif command == "recommend":
            recommend_activity()
        elif command == "perceptron":
            demonstrate_preception()

        elif command == "exit" or command == "quit":
            print(f"Mini Alexa : goodbye {name}! Have a great day.")
            break
        else :
            print("Mini Alexa: Sorry, I didn't understand that command.")


if __name__ == "__main__":
    main()