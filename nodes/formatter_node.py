def formatter_node(state):

    if state["route"] != "structured":
        return state

    data = state.get("structured_data")

    if not data:
        return {**state, "final_answer": "No matching records found in database."}

    result = ""

    for row in data:
        result += (
            f"Crop: {row[0]}\n"
            f"Year: {row[1]}\n"
            f"Season: {row[2]}\n"
            f"State: {row[3]}\n"
            f"Area: {row[4]}\n"
            f"Production: {row[5]}\n"
            f"Rainfall: {row[6]}\n"
            f"Fertilizer: {row[7]}\n"
            f"Pesticide: {row[8]}\n"
            f"Yield: {row[9]}\n\n"
        )

    return {**state, "final_answer": result.strip()}
