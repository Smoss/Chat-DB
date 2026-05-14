from functools import singledispatch
from langchain.messages import HumanMessage, AIMessage, ToolMessage
from typing import Any


@singledispatch
def return_data(message: Any) -> str:
    return ""


@return_data.register
def _(message: HumanMessage) -> str:
    return ""


@return_data.register
def _(message: AIMessage) -> str:
    result = ""
    reasoning_content = message.additional_kwargs.get("reasoning_content")
    if reasoning_content:
        result += (
            f"Reasoning\n\n{message.additional_kwargs.get('reasoning_content')}\n\n"
        )
    result += str(message.content)
    return result


@return_data.register
def _(message: ToolMessage) -> str:
    return f"Called tool: {message.name} with args {message.content}\n"
