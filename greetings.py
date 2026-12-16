def get_user_name():
    name = input("Hi! I'm Mini Alexa. What is your name? ")
    if name == "":
        name = "Friend"

    return name

def built_getting(name):
    return f"hi! Nice to meet you {name}, Welcome to Mini ALexa."
