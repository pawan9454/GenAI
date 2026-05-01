#Simple chatbot

def simplebot():
    print ("I am a simple chatbot. Type exit to close the conversation")
    
    
    while True:
        user_input = input ("You: ")
        if user_input.lower() == 'exit':
            print ("Chatbot: GoodBye")
            break
        else:
            print(f"chatbot: you said '{user_input}'")
            
            
simplebot()
        