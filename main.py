from ascii_magic import AsciiArt

GOLD = "\033[93m"
BLUE = "\033[94m"
GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
RESET = "\033[0m"

def display_logo():
    eagle = AsciiArt.from_image("assets/eagle.png")
    eagle.to_terminal(columns=50)

def main_menu():
    print(f"{GOLD}=============================")
    print("         EAGLE MOBILE        ")
    print(f"============================={RESET}")

    print(f"{BLUE}1. Manage Contacts{RESET}")
    print(f"{CYAN}2. Internet Search{RESET}")
    print(f"{GREEN}3. Manage Task{RESET}")
    print(f"{RED}4. Exit{RESET}")

    print(f"{GOLD}============================={RESET}")

def handle_choice(choice):
    if choice == "1":
        print("Opening Contacts...")
    elif choice == "2":
        print("Internet Search...")
    elif choice == "3":
        print("Opening Task Manager...")
    elif choice == "4":
        print("Exiting...")
        return False
    else:
        print("Invalid option.")

    return True
        
def run_phone():
    display_logo()

    while True:
        main_menu()
        choice = input("Select an option: ")

        if handle_choice(choice) == False:
            break
if __name__ == "__main__":
    run_phone()
    
