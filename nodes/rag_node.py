from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

def rag_node(state):

    if state["route"] != "rag":
        return state

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": state["question"]}],
        temperature=0.3,
        max_tokens=200
    )

    answer = response.choices[0].message.content

    return {**state, "final_answer": answer}
