# import webbrowser
# from dateline import datetime
# url = "https://codeplatoon.github.io/curriculum/"
# webrowser.open(url)

visited_sites = ['google.com', 'facebook.com', 'x.com']

def history():
    for site in visited_sites:
        print(f'You have previously visited {site}')

history()