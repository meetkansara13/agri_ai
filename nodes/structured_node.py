from core.db import get_connection
import re

def structured_node(state):

    if state["route"] != "structured":
        return state

    question = state["question"].lower()

    conn = get_connection()
    cursor = conn.cursor()

    base_query = "SELECT * FROM crop_data WHERE 1=1"
    values = []

    # Crop filter
        
    if "rice" in question:
        base_query += ' AND lower("Crop") = %s'
        values.append("rice")

    if "wheat" in question:
        base_query += ' AND lower("Crop") = %s'
        values.append("wheat")

    # Year filter
    year_match = re.search(r"\b(19|20)\d{2}\b", question)
    if year_match:
        year = year_match.group()
        base_query += ' AND "Crop_year" = %s'
        values.append(int(year))

    # State filter
    if "gujarat" in question:
        base_query += ' AND lower("State") = %s'
        values.append("gujarat")


    if "punjab" in question:
        base_query += " AND lower(State) = %s"
        values.append("punjab")

    base_query += " LIMIT 5"

    cursor.execute(base_query, tuple(values))
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    if not rows:
        return {**state, "structured_data": None}

    return {**state, "structured_data": rows}
