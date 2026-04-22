import random
import re #Process user input
from colorama import Fore,init #Colored output in the terminal
init(autoreset=True)
# Travel options
places={
    "Beach":["Maldives","Diani","Bali","Hawaii","Zanzibar"],
    "City":["Copenhagen","London","Nairobi","Mombasa","Paris","Doha"],
    "Mountains":["Kilimanjaro","Everest","K2","Lhotse","Etna","E15"],
    "Rivers":["Amazon","Nile","Yellow River","Missisipi","ob","Niger"],
    "Oceans":["Pacific","Indian","Atlantic","Arctic","Southern Ocean"],
    "Countries":["UK","USA","Qatar","Lebanon","Morocco","Nigeria","Ghana","South Africa","Rwanda","Tanzania"]
}
# Function- Clean user input
def clean(text):
    return re.sub(r"\s+"," ",text.strip().lower()) # Converts the text to lower case, removes special characters and unecessary spaces
# Suggest the place of travel
def suggest_place():
    print(Fore.LIGHTMAGENTA_EX+"Bot:Which type of place do you want to go?")
    trip_type=clean(input(Fore.BLUE+"You:"))
    if trip_type in places:
        destination=random.choice(places[trip_type])
        print(Fore.GREEN+f"You should try out {destination}")
    else:
        print(Fore.RED+"I cannot make a suggestion for that category")
# Display the menu
def menu():
    print(Fore.YELLOW+"Bot: Travelling Suggestions:")
    print(Fore.YELLOW+("• Type 'travel' to get suggestions menu"))
    print(Fore.YELLOW+("• Type 'exit' to quit"))
# Main Function
def chat():
    print(Fore.CYAN+"🙃Welcome to Travelbot!")
    # Display the menu
    menu()
    while True:
        user_input=clean(input(Fore.MAGENTA+"You:"))
        if 'travel' in user_input or"suggest" in user_input:
            # Display the travelling options
            suggest_place()
        elif 'exit' in user_input or 'quit' in user_input or 'close' in user_input:
            print(Fore.LIGHTCYAN_EX+"Goodbye........")
        else:
            print(Fore.YELLOW+"Sorry I cannot understand the command")
if __name__=="__main__":
    chat()
    