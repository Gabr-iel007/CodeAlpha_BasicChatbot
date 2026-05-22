#This is a mini chatbot project from CodeAlpha,
#it is made in a dialogue format showcasing a few responses from the bot(chatty) to the user....


# This is the beginning of the function
def chatbot():

    while True:

        user = input("You:").lower().strip()# User inputs a word or sentence for chatty to respond

        if user in ["hello","sup","yo","what's up","hola","hello there" ]: #Accept several greeting variations from the user
            print("Hey there!!!")
        elif user == "how are you":
            print("I'm fine!")
        elif user == "what is your name":
            print("my name is chatty")
        elif user =="nice to meet you chatty":
            print("nice to meet you too!")
        elif user == "what can you do":
            print("I have been programmed to have a basic conversation with you!!")
        elif "thank" in user:
            print("You are welcome!!")
        elif user == "bye":
            print("Goodbye!")
            break# Exit the chatbot when the user says bye
        else:
            print("Can you say that differently")



chatbot()     