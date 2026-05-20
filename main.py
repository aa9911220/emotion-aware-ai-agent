from agent import agent

print("""
🤖 Emotional Support Agent

Hi! I am an emotional support chatbot.
You can safely share your feelings or thoughts here.
I will listen and support you without judgment.

(Type 'exit' to quit)
""")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Take care of yourself. I'm always here if you need support 💛")
        break

    response = agent(user_input)

    print("\nBot:", response)