from textual import on, work
from textual.app import App, ComposeResult
from agent.agent import agent
from textual.containers import HorizontalGroup, VerticalScroll
from textual.widgets import Footer, Header, Input, Markdown

from agent.display import return_data


class Prompt(Markdown):
    """Markdown for the user prompt"""


class Response(Markdown):
    BORDER_TITLE = "DB"


class FileDb(App):
    AUTO_FOCUS = "Input"
    CSS = """
        Response {
            border: wide $success
        }
"""

    def compose(self):
        yield Header()
        with VerticalScroll(id="chat-history"):
            yield Response()
        yield Input(placeholder="What is your query?")
        yield Footer()

    def on_mount(self):
        self.responses = []

    @on(Input.Submitted)
    async def on_input(self, event: Input.Submitted) -> None:
        chat_view = self.query_one("#chat-history")
        event.input.clear()
        await chat_view.mount(Prompt(event.value))
        await chat_view.mount(response := Response())
        self.send_prompt(event.value, response)

    @work(thread=True)
    def send_prompt(self, prompt: str, response: Response) -> None:
        result = agent.invoke(
            {"messages": [{"role": "user", "content": prompt}]},
        )
        display = ""
        for val in result["messages"]:
            display += "-----\n\n"
            display += return_data(val)

        self.call_from_thread(response.update, display)


if __name__ == "__main__":
    app = FileDb()
    app.run()
    # while True:
    #     request = input()
    #     result = agent.invoke(
    #         {"messages": [{"role": "user", "content": request}]},
    #     )
    #     print(result["messages"][-1].content_blocks)
