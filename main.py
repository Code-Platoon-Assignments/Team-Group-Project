def main_menu():
    print("=============================")
    print("         EAGLE MOBILE        ")
    print("=============================")
    
    print("1. Manage Contacts")
    print("2. Internet Search")
    print("3. Manage Task")
    print("4. Exit")


    print("=============================")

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
    while True:
        main_menu()
        choice = input("Select an option:")

        if choice == "1":
            print("Opening Contacts...")
        elif choice == "2":
            print("Internet Search...")
        elif choice == "3":
            print("Opening Task Manager...")
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid option.")
if __name__ == "__main__":
    run_phone()
    
