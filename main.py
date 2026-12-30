import requests

try:
    while True:
        book = input("Enter book name: ")


        #Uses book title and searches in the Open Library Website. 
        response_search_book = requests.get(
            f"https://openlibrary.org/search.json?title={book}&fields=title,author_name,subject&limit=1"
            )
        data = response_search_book.json()

        #Checks if the book exists.
        numFound = data['numFound']
        if numFound == 0: 
            print("No book found\n")
            continue

        #Information about the searched book.
        authors = data['docs'][0].get("author_name", [])
        author = authors[0] if authors else None
        title = data['docs'][0]['title']
        subjects = data['docs'][0].get("subject", [])

        #Prints the author name and title of the first search.
        print(f"\nBook Found:\nAuthor: {author}\nTitle: {title}\n")

        #If the book has no subjects, the system cannot find identical books.
        if not subjects:
            print("ERROR! Similar book cannot be identified. " \
            "Subjects list does not exist!\n ")
            continue


        #Creates list of subjects, removing & symbol if exists.
        cleaned_subjects = []
        for subject in subjects:
            for word in subject.split("&"):
                cleaned_subjects.append(word.strip())

        #Returns the list of all the genres related to the book found.
        genres = " OR ".join(f'"{subj}"' for subj in cleaned_subjects)


        print("\nRecommended Next Read: \n")


        #Books by same author:
        same_author_books = requests.get('https://openlibrary.org/search.json', params= { 
            "q": f'author:"{author}" AND subject:({genres}) AND NOT title:"{title}"',
            "fields": "title,author_name,subject",
            "limit": 100
        })

        data = same_author_books.json()

            #Checks the number of returns suich that the total number of returns =5
        same_author_picks = data['docs'][:2]
        same_genre_rec_number = 5 - len(same_author_picks)
        for book in same_author_picks:
            print(f"{book['title']} by {author}")


        #Books belonging to same genre:
        #Creates batches of 5 subjects each for search.
        batches = []
        for start in range(0, len(cleaned_subjects), 5):
            batch = cleaned_subjects[start:start + 5]
            batches.append(batch)

        #Searches top 5 books in each genre batch and add it to a list.
        same_genre_books_list = []
        for lists in batches:
            genres = " OR ".join(f'"{subject}"' for subject in lists)
            same_genre_books = requests.get('https://openlibrary.org/search.json', params= { 
                "q": f'subject:({genres}) AND NOT author:"{author}"',
                "fields": "title,author_name,subject",
                "limit": 5
            })

            #Handles API error.
            if same_genre_books.status_code != 200:
                continue

            data = same_genre_books.json()
            same_genre_books_list.extend(data['docs'])

        #Return the books falling under same genre.
        for book in same_genre_books_list[:same_genre_rec_number]:
            print(f"{book['title']} by {book['author_name'][0]}")
        print("\n\n\nPress Ctrl + C to exit. \n")

except KeyboardInterrupt:
    print("\n Exiting book finder.")
