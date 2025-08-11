
from typing import TypedDict, Literal
class State(TypedDict):
    user_input: str
    role: Literal["secretary","coach","travel","nutrition","doctor","cs"]
    memory: dict
def orchestrate(state: State) -> State:
    return state
