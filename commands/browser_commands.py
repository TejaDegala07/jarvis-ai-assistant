# Browser commands - Handles browser automation
import webbrowser
from urllib.parse import quote


def search_google(query):

    url = (
        "https://www.google.com/search?q="
        + quote(query)
    )

    webbrowser.open(url)


def search_youtube(query):

    url = (
        "https://www.youtube.com/results?"
        "search_query="
        + quote(query)
    )

    webbrowser.open(url)