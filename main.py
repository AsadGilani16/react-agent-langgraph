from graph import workflow

def main():
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        result = workflow.invoke({"messages": [("human", user_input)]})
        print(f"Agent: {result['messages'][-1].content}\n")


if __name__ == "__main__":
    main()