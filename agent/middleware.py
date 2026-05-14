from langchain.agents.middleware import wrap_model_call, ModelRequest, ModelResponse
from typing import Callable
from agent.tools import get_files


@wrap_model_call
def state_base_tools(
    request: ModelRequest, handler: Callable[[ModelRequest], ModelResponse]
) -> ModelResponse:
    state = request.state

    message_count = len(state["messages"])

    # Require that the first step is getting the list of files
    if message_count < 3:
        tools = [get_files]
        request = request.override(tools=tools)  # type: ignore

    return handler(request)
