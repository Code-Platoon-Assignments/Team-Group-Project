from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.theme import Theme

import contacts
import search
import tasks

console = Console(theme=Theme({"prompt.choices": "dodger_blue1"}), highlight=False)

PHONE_ART = """

 ----------------
|                |
|     ------     |
|    |      |    |
|    |      |    |
|    |      |    |
|     ------     |
|    1   2   3   |
|    4   5   6   |
|    7   8   9   |
|    *   0   #   |
|                |
 ----------------
"""


def show_menu():
    console.print(PHONE_ART, style="sky_blue2", markup=False)
    options = (
        "[bold sky_blue1]1.[/bold sky_blue1] Contacts\n"
        "[bold sky_blue1]2.[/bold sky_blue1] Internet Search\n"
        "[bold sky_blue1]3.[/bold sky_blue1] Tasks\n"
        "[red]4.[/red] Exit"
    )
    console.print(
        Panel.fit(options, title="Terminal Phone", border_style="dodger_blue2")
    )


def main():
    while True:
        show_menu()
        choice = Prompt.ask(
            "Choose an option", choices=["1", "2", "3", "4"], console=console
        )

        if choice == "1":
            contacts.run()
        elif choice == "2":
            search.run()
        elif choice == "3":
            tasks.run()
        else:
            console.print("[dodger_blue1]Goodbye![/dodger_blue1]")
            break


if __name__ == "__main__":
    main()
