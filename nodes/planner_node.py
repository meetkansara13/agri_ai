def planner_node(state):
    question = state["question"].lower()

    dataset_keywords = [
        "crop", "region", "yield", "rainfall",
        "temperature", "soil", "irrigation",
        "fertilizer", "harvest", "weather",
        "production", "area", "state", "year"
    ]

    if any(word in question for word in dataset_keywords):
        route = "structured"
    else:
        route = "rag"

    return {**state, "route": route}
