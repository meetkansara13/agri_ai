def guard_node(state):
    question = state["question"].lower().strip()

    greetings = ["hi", "hello", "hey", "hii"]

    if question in greetings:
        return {
            **state,
                "final_answer": (
                    "🌾 Hello! I am AgriDataBot.\n\n"
                    "You can ask me about:\n"
                    "- Crop production\n"
                    "- Yield\n"
                    "- Rainfall\n"
                    "- Fertilizer usage\n"
                    "- Pesticide usage\n"
                    "- Crop data by state or year\n\n"
                    "I'm here to help you!"
                    ),
            "valid": False
        }

    allowed_keywords = [
        "crop", "production", "year", "state",
        "area", "rainfall", "fertilizer",
        "pesticide", "yield", "compare", "top"
    ]

    if not any(keyword in question for keyword in allowed_keywords):
        return {
            **state,
            "final_answer": "❌ I am a data-oriented agriculture AI.\nPlease ask questions related to the crop dataset.",
            "valid": False
        }

    return {**state, "valid": True}