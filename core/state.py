from typing import TypedDict, Optional
import pandas as pd

class GraphState(TypedDict):
    question: str
    route: Optional[str]
    valid: Optional[bool]
    structured_data: Optional[pd.DataFrame]
    final_answer: Optional[str]
