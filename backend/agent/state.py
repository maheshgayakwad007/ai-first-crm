from typing import TypedDict

class CRMState(TypedDict):
    user_input: str
    current_form: dict
    tool_name: str
    fields: dict
    message: str