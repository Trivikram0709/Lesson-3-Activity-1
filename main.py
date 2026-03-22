import re , random 
from colorama import Fore , init
init(autoreset=True) #autoreset ensures each print reset after use
destinations = { "beaches": ["Bali","Goa","Lankawi"], "mountains": ["Swiss Apls","Himalayas","Ooty"],"cities" : ["Pairs","Tokyo","Sydney"]}
jokes = [ "why do programes don't like nature? \ntoo many bugs", "why di the computer go to the doctor?\n cuz it had virus", "why do the travelers always to warm? \n Because of all their  hot spots"]
# Helper function helps to normalize the user input(remove extra space, make lower cases)
def normalize_input(text):
    return re.sub(r"\s+"," ", text.strip().lower())
#provides travel recommendations (recursive of user rejects suggestion)
def recommend():
    print(Fore.CYAN + "TravelBot : Beaches mountains or cities?")
    preference=input(Fore.YELLOW + "You: ")
    preference=normalize_input(preference)

    if preference in destinations:
        suggestion=random.choice(destinations[preference])
        print(Fore.GREEN +f"TravelBot: how about {suggestion}?")
        print(Fore.CYAN +"TravelBot: do you like it or not? \n yes or no?" )
        answer= input(Fore.YELLOW + "You:").lower()

        if answer=="yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}!")
        elif answer=="no":
            print(Fore.RED + "TravelBot: Let's try another")
            recommend()
        else:
            print(Fore.RED + "Sorry! I dont have that time of Destination.")
            recommend()
def packing_tips():
    print(Fore.CYAN + "TravelBot: Where to?")
    location= normalize_input(input(Fore.YELLOW+ "You: "))
    print(Fore.CYAN + "TravelBot: How many days?")
    days =input(Fore.YELLOW + "You: ")
    print(Fore.GREEN + f"TravelBot : Packing tips  for {days} days in {location}:")
    print(Fore.GREEN +"-Pack clothes.")
    print(Fore.GREEN +"-Bring charger.")
    print(Fore.GREEN +"-Check the weather forecast.")
def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")
def show_help():
    print(Fore.MAGENTA+ "\ncan:")
    print(Fore.GREEN+"-suggest travel spots(say 'recommendation')")
    print(Fore.GREEN+ "- Offer packing tips (say 'packing')")
    print(Fore.GREEN+ "-Tell a joke (say 'joke')")
    print(Fore.CYAN+ "Type 'exit' or 'bye' to end\n")
def chat():
    print(Fore.CYAN + "Hi! I'm TravelBot.")
    name=input(Fore.YELLOW + "what's your name?")
    print(Fore.GREEN+ f"Nice to meet you, {name}!")

    show_help()

    while True:
        user_input=input(Fore.YELLOW+f"{name}:")
        user_input=normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input:
            print(Fore.CYAN + f"Have a safe journey! Goodbye!")
            break
        else:
            print(Fore.RED+ f"Could you rephrase {name}?")
#Run the chatbot
if __name__ =="__main__":
    chat()