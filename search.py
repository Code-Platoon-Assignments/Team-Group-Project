import webbrowser
from rich.console import Console
from storage import load_csv, save_csv

console = Console()

HISTORY_FILE = "search_history.csv"
FIELDNAMES = ["query", "url"]


def create_search_url(query):
    formatted_query = query.strip().replace(" ", "+")
    return f"https://www.google.com/search?q={formatted_query}"


def get_history():
    return load_csv(HISTORY_FILE)


def save_search(query):
    url = create_search_url(query)
    history = get_history()
    history.append({"query": query.strip(), "url": url})
    save_csv(HISTORY_FILE, history, FIELDNAMES)
    return url


def clear_history():
    save_csv(HISTORY_FILE, [], FIELDNAMES)


def run():
    while True:
        console.print("\n[bold sky_blue2]--- Internet Search ---[/bold sky_blue2]")
        console.print("1. Search the web")
        console.print("2. View search history")
        console.print("3. Clear search history")
        console.print("4. Back to main menu")

        choice = input("\nChoose an option (1-4): ").strip()

        if choice == "1":
            query = input("What do you want to search for? ").strip()
            if query == "":
                console.print("[yellow]Please type something to search.[/yellow]")
            else:
                url = save_search(query)
                console.print(f"[green]Opening browser for:[/green] {query}")
                webbrowser.open(url)

        elif choice == "2":
            history = get_history()
            if not history:
                console.print("[yellow]No search history yet.[/yellow]")
            else:
                console.print("\n[bold sky_blue2]Search History:[/bold sky_blue2]")
                for i, item in enumerate(history, start=1):
                    console.print(f"{i}. {item['query']} - {item['url']}")

        elif choice == "3":
            clear_history()
            console.print("[red]Search history cleared.[/red]")

        elif choice == "4":
            break

        else:
            console.print("[red]Invalid choice. Please enter 1, 2, 3, or 4.[/red]")

if __name__ == "__main__":
    run()