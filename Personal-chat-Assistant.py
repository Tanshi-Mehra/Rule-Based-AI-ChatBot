#MINI PROJECT2 
#AI  Study Buddy (Rule-Based Chat Assistant in python)
# Objective -- TO create a conversational AI assistant using Python's core logic -string matching , functions,dictionaries and loops
import datetime
import time
presentHour = datetime.datetime.now().hour
name=input("Swagat h,enter your name please : ")
if 5 <= presentHour < 12:
    print("Good Morning,", name)
elif 12 <= presentHour < 17:
    print("Good Afternoon,", name)
elif 17 <= presentHour < 21:
    print("Good Evening,", name)
else:
    print("Hello,", name)   # night time


print("Namaste!! welcome to Rule Based Chat bot/Buddy ChatBot")
print("You can ask me basic question,Type 'bye' to exit form the bot")

# chatbot Memory creation 

responses={
    "hello":"hi,Welcome. how can i help you",
    "how are you":"I am fine .Thank you",
    "who are you":"I am smart ai chatbot",
    "motivate me":"keep going. every bug of your project makes you a better developer",
    "happy":"great to hear that",
    "dictionary kya hota hai python mai":"built in datatype used to store data or info in form of the key value pair"
}



# Method/Functions to get response of chatbot

def getResponseOfBot(userquestion):
    userquestion=userquestion.lower()
    for eachKey in responses:
        if eachKey in userquestion:
            return responses[eachKey]

    return "I am not able to that I am in learning mode !! and I will learn it soon"


#take user input
while True:
    userInput=input("please ask your questions:")
    if "bye" in userInput.lower():
        break
    reply=getResponseOfBot(userInput)
    print("Bot response:",reply)
    
    