# Book Finder

Book Finder is a Python command-line app that recommends up to five books based on a title you enter. It uses the Open Library API to find the book’s author and subjects, then searches for other books you might want to read.
I built this project to learn how to send API requests, read JSON responses, and use the result of one request to build the next.


## How it works

1. Enter a book title. The app displays the first matching title and author so you can see which book it found.
2. It looks for up to two other books by the same author that share a subject with your book.
3. It fills the remaining spots with books by other authors. It searches subjects in batches of five so each request stays short.

A recommendation can match any one of the book’s subjects. If Open Library has no subjects listed, the app tells you and asks for another title.


## Setup and usage

With Python 3 installed, run these commands on 
1. macOS or Linux:

```
git clone https://github.com/Navdeep-Singh-018/Book-Finder-API.git
cd Book-Finder-API
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

2. Windows (Powershell)
```
git clone https://github.com/Navdeep-Singh-018/Book-Finder-API.git
cd Book-Finder-API
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Enter a title when prompted. Press Ctrl + C to exit.


## Example

When I entered `cant hurt me`, the app found *Can't Hurt Me* by David Goggins. It suggested *Never Finished* by the same author and *The Laws of Human Nature* by Robert Greene among the other recommendations.


## Limitations

- A broad search like `Harry Potter` uses the first matching book. Entering the full title helps narrow the search.
- Results depend on the subjects in Open Library’s catalog. Some are broad labels, such as “New York Times bestseller.”
- If a subject search is temporarily unavailable, the app skips that batch and may return fewer than five recommendations.
