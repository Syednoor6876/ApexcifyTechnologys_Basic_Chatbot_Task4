def chatbot():

  print("welcome to Ai Assistant! Type 'quit' to exit. " )

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Assistant: Hello Sir How May I help You")
    elif user_input == "how are you":
        print("Assistant: I'm Fine Thanks.!")
    elif user_input == "bye":
        print("Assistant: Have A nice Day Good Bye..!")
        break
    elif user_input == "quit":
        print("Assistant: See you later!")
        break
    else:
        print("Assistant: Sorry I didn't understand that.")
    
if __name__ == "__main__":
    chatbot()
