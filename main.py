# Greeting Users 
print("Hello I Am Your Chat Bot! How can I help You Today?")
print("You can Type Exit  any time to Exit from Chat!")

# Chat BOt Memory 

responses = {
    "hello":"Hi , How can I Help You ?",
    "how are you": "I am Fine! What About You ?",
    "good":"Great To Hear That!",
    "who are you": "I am a ChatBot!",
    "what is your name": "AI ChatBot",
    "motivate me": "Never Give Up!",

}

#Function that will response 

def responseBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
    return "I am not able to Tell that yet. I am still Learning -!"


# User Input

while True:
    userInput=input("Ask Your Question:")
    reply=responseBot(userInput)
    print("Response ->",reply)

    if "bye" in userInput.lower():
        break
    


