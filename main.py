import requests


while True:
    book = "harry potter"
    book = input("Enter book name: ")


    #Searches the book and retusn the authot, title, and the subject list.
    response_search_book = requests.get(f"https://openlibrary.org/search.json?title={book}&fields=title,author_name,subject&limit=1")
    data = response_search_book.json()


    Subjects = data['docs'][0]['subject']
    Findings = data['numFound']
    Author = data['docs'][0]['author_name'][0]
    Title = data['docs'][0]['title']


    print(f"\nBook Found:\nAuthor: {Author}\nTitle: {Title}\n\n")


    #Splits the words containing "&"symbol:
    cleaned_subjects = []
    for subject in Subjects:
        for word in subject.split("&"):
            cleaned_subjects.append(word.strip())




    #To test if cleaned subjects list has "&" symbol in it
    for w in cleaned_subjects:
        if "&" in w:
            print(True)
        else:
            continue



    genres = " OR ".join(f'"{subj}"' for subj in cleaned_subjects)




    print("\nRecommended Next Read: \n")

    same_author_books = requests.get('https://openlibrary.org/search.json', params= { 
        "q": f'author:"{Author}" AND subject:({genres}) AND NOT title:"{Title}"',
        "fields": "title,author_name,subject",
        "limit": 2 
    })


    data = same_author_books.json()

    # print(same_author_books.status_code)
    for i in range (0, len(data['docs'])):
        print(f"{data['docs'][i]['title']} by {Author}")


    same_genre_books = requests.get('https://openlibrary.org/search.json', params= { 
        "q": f'subject:({genres}) AND NOT author:"{Author}"',
        "fields": "title,author_name,subject",
        "limit": 3
    })
    if same_genre_books.status_code != 200:
        print("Same-Genre search failed:", same_genre_books.status_code)
        print(same_genre_books.text)
        continue

    data = same_genre_books.json()

    for i in range (0, len(data['docs'])):
        print(f"{data['docs'][i]['title']} by {data['docs'][i]['author_name'][0]}")
        
    
    print("\n")