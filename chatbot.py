#Codealpha_Chatbot

def chatbot_response(user_choice) :
    user_choice = user_choice.lower()

    if "hello" in user_choice or "hi" in user_choice :
        return "Hey! How are you buddy?"
    
    elif "i'm fine" in user_choice or " i'm good"  in user_choice :
        return "Nice to hear that buddy."
    
    elif "how are you" in user_choice :
        return "I'm doing great buddy. Thanks for asking. " 
    
    elif "what's your name?" in user_choice:
        return "I'm a simple python chatbot craeted by you."
    
    elif "bye" in user_choice :
        return "Alright, bye buddy! Take care of yourself and stay healthy buddy."

    else :
        return "Sorry! I cann't understand buddy."
    
print("Wellcome buddy!!")
print("Chatbot : Type something.")
print("Type 'bye' to exit from this chat.")
while(True) :

    user = input("You : ")

    response = chatbot_response(user)

    print("Chatbot : ", response)

    if "bye" in user.lower():
     break