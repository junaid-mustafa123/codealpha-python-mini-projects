# ✅
# TASK : Basic Chatbot 
# Goal: Build a simple rule-based chatbot. 
# Scope: 
# ● Input from user like: "hello", "how are you", "bye". 
# ● Predefined replies like: "Hi!", "I'm fine, thanks!", "Goodbye!" . 
# Key Concepts Used: if-elif, functions, loops, input/output. 

print("---------------------------------")
print("          Basic Chatbot    ")
print("---------------------------------")
def chatbot(user):
    if user in ["hello","hi","hy"]:
        print("Hi")
    elif user =="how are you":
        print("I'm fine, thanks!")
    elif user == 'bye':
        print("Goodbye!")
    elif user == 'stop':
        print("-------------------------")
        print("Chat ended .Good bye !")    
    else:
        print("---------------")
        print("INAVLID INPUT")   
        print("-----------------") 
while True:
    u = input("Enter what you want to say : ").strip().lower()
    chatbot(u) 
    if u =='stop':
        print("----------------")
        print("HOPE YOU ENJOY")
        print("----------------")
        break






