import random

name = input("What is your name? ")
print("Welcome, ranooch hehehe!")

feeling = input("So how are you doing? ")
print("I'm doing well too, in case u asked. Hmph 😤")

no_responses = [
    "Come on...",
    "Saaay yess!",
    "Say it!",
    "plzzz... say it 😩",
    "say its",
    "I dare you to say 'gogo' 😈"
]

answer = "wanna know smtg?"

while not ("yes" in answer.lower() or "gogo" in answer.lower()):
    answer = input("wanna know smtg?")
    
    if answer.lower() == "no":
        print(random.choice(no_responses))
    elif not ("yes" in answer.lower() or "gogo" in answer.lower()):
        print("Please answer with 'yes', 'gogo', or 'no'.")

print("Did u know 'gogo' means 'yes' in baby language? heheh. Anyways, u're such a lovely person to my heart 💖")


