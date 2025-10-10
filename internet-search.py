import webbrowser
search = input("What do you want to search:")
url = "https://www.google.com/search?q=" + search #sets URL
webbrowser.open(url) #opens url

store_search = [] #variable that stores URL
store_search.append(url)
print(store_search)