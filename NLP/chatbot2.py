#sentence matching or keyword matching chatbot

def simplechatbot():
    print ("This is simple chatbot, type 'exit' to end the conversation")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit","quit","buy"]:
            print ("Bye, Have a good Day")
            break
        elif "Hello" in user_input.lower():
            print ("chatbot: Hello how I can assist you ?") 
        elif "how are you" in user_input.lower():
            print ("chatbot: I am just a program, Thanks for asking")
        elif "who can create this chabot" in user_input.lower():
            print ("chatbot: created by pawan ")
        else :
            print ("chatbot : Sorry I am unable to answer this question, can you ask something else")
simplechatbot()
