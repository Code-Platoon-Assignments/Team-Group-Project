import webbrowser
import urllib.parse

def search_web():
    query=input("Enter a search query: ")
    if not query:
        print("Invalid query")
        return "Failed search"
    # query=query.replace(" ", "+")
    encoded_query = urllib.parse.quote_plus(query)
    url= f"https://google.com/search?q={encoded_query}"
    webbrowser.open_new(url)
    return query

def view_history(search_history):
    if not search_history:
        return "No search history yet..."
    
    history=""
    for idx, search in enumerate(search_history):
        history+=f"Search {idx+1} {search} "
    print(history)

def use_internet():
    past_results=[]
    while True:
        print(
            """
            Search Options:
            1. Search Google
            2. View Search History
            3. Back To Home
            """
        )
            
        option=input("Select an option 1-3")
        option=int(option)
        if option == 1:
            query=search_web()
            past_results.append(query)
        elif option == 2:
            view_history(past_results)
        elif option == 3:
            print("HAVE A NICE DAY!")
            break
        else:
            print("ENTER A VALID INPUT!")
    #home page function goes here
    
# def url_lib_web():
#     http=urllib3.PoolManager()
#     resp = http.request("GET", "https://gprivate.com/search/index.html?q=#gsc.q=Chinese+food+near+me")
#     resp=resp.json()
#     print(resp)
    
# url_lib_web()

use_internet()

