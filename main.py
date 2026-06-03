from agents.rag_agent import agent

while True:

    query = input("\nAsk Question: ")

    if query.lower() == "exit":
        break

    response = agent.invoke({
        "messages": [
            ("user", query)
        ]
    })

    print("\nFINAL ANSWER:\n")

    print(
        response["messages"][-1].content
    )