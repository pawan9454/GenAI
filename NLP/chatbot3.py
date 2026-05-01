#sentence matching or keyword matching chatbot
def simplechatbot1():
    responses = { 
                 ("hello", "hi", "hey") : "Hello, how can I assist you ?.",
                 ("how are you", "how are you doing") : "I am just a program, Thanks for asking.",
                 ("your name is", "who are you") : "I am a simple chatbot created by pawan.",
                 ("help", "support") : "Sure, I am here to help you. What do you need assistance with?",
                 ("exit", "quit", "bye") : "Bye, Have a good Day." 
                 
    }
    
    def get_response(user_input):
        user_input = user_input.lower()
        for keywords, response in responses.items():
            if any(keyword in user_input for keyword in keywords):
                return response
        return "Sorry, I am unable to answer this question, can you ask something else?"
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Chatbot:", responses[("exit", "quit", "bye")])
            break
        response = get_response(user_input)
        print("Chatbot:", response)
        
simplechatbot1()
        
    
    