from rules import main, randomCoutry, Ctx
from gen_vars import get_vars

from textual import on
from textual.app import App
from textual.widgets import Header, Input, Label

varss = get_vars()

base = Ctx(
    wordle = varss["wordle"],
    country = randomCoutry(),
    moon = varss["moon"]
    )

class PasswordGame(App):

    CSS = """
    Screen {
    align: center top;
    }

    #Input {
        min-width: 60;
        width: auto;
        margin: 10 0 4 0;
    }
    """

    def compose(self):
        yield Header(show_clock=True)
        yield Input(placeholder="Password:", id="Input")
        yield Label(id="Label")

    @on(Input.Submitted, "#Input")
    def save_input_check(self, event: Input.Submitted):
        self.pswd = event.value

        rules = main(self.pswd, base)
        self.query_one("#Label", Label).update(rules)

if __name__ == "__main__":
    PasswordGame().run()