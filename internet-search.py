# import webbrowser
# from dateline import datetime
# url = "https://codeplatoon.github.io/curriculum/"
# webrowser.open(url)
def browser():
    visited_sites = []
    def search():
        while True:
            new_search = visited_sites.append(input("Which site do you want to visit?"))
            confirm_complete = input("Do you want to visit another site? Respond Y for yes or N for no")
            if confirm_complete == 'Y':
                continue
            elif confirm_complete == 'N':
                break
            else:
                print("Please enter a valid response:")
                continue
            
    search()

    def history():
        for site in visited_sites:
            print(f'You have previously visited {site}')

   
    history()
browser()