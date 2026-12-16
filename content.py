import random

quotes = [
    "Believe in yourself and keep moving forward.",
    "Small steps every day lead to big results.",
    "Don't stop when you are tired. Stop when you are done.",
    "Success comes from consistency and hard work.",
    "Your future is created by what you do today."
]

jokes = [
    "why do programmers prefer dark mode? Because light attracts bugs!",
    "why did the computer go to the doctor? It has a virus!",
    "why was the python programmer confused ? Because he couldn't find his indentation!"
]
facts = [
    "A day on venus is longer than its year.",
    "Honey can remain edibke for thousands of years when stored properly,",
    "Octupus have three hearts",
    "Python was named after Monty Python, not the snake."
]

def get_random_quote():
    return random.choice(quotes)

def get_random_joke():
    return random.choice(jokes)

def get_random_fact():
    return random.choice(facts)