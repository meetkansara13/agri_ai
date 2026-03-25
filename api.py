from fastapi import FastAPI
from pydantic import BaseModel
from core.graph import build_graph
from core.db import get_connection

app = FastAPI()
graph = build_graph()


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):

    try:
        result = graph.invoke({
            "question": request.question,
            "route": None,
            "valid": None,
            "structured_data": None,
            "final_answer": None
        })

        return {"answer": result["final_answer"]}

    except Exception as e:
        print("ERROR OCCURRED:", e)
        return {"error": str(e)}
