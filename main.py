from graph import workflow

def main():
    config1 = {"configurable": {"thread_id":"1"}}
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        result = workflow.invoke({"messages": [("human", user_input)]}, config1)
        print(f"Agent: {result['messages'][-1].content}\n")


if __name__ == "__main__":
    main()