import requests


while True:
    book = "harry potter and the chamber of secrets"
    book = input("Enter book name: ")


    response_search_book = requests.get(f"https://openlibrary.org/search.json?title={book}&fields=title,author_name,subject&limit=1")
    data = response_search_book.json()


    subject = data['docs'][0]['subject']
    Findings = data['numFound']
    Author = data['docs'][0]['author_name'][0]
    Title = data['docs'][0]['title']
    print(f"\nBook Found:\nAuthor: {Author}\nTitle: {Title}\n\n")


    print("Genres: \n")
    subj_num_dict = {}
    for num,subj in enumerate(subject, start=1):
        subj_num_dict[num] = subj
        print(num, subj)


    genres = input("\n\nEnter the number of genre(s) you are looking for (without commas): ")
    genre_nums = genres.split()

    genres_selected_list = []
    for i in genre_nums:
        genres_selected_list.append(subj_num_dict[int(i)])


    genres_selected_set = set(genres_selected_list)
    genres_selected = " OR ".join(f'"{genre}"' for genre in genres_selected_set)
    print(genres_selected)



    # print(type(genres_selected))
    # print(f'https://openlibrary.org/search.json?q=author_name:"{Author}" AND subject: ("{genres_selected}") AND NOT title:"{Title}"&fields=title,author_name,subject&limit=2&page=1')



    print("Recommended Next Read: \n")

    same_author_books = requests.get(f'https://openlibrary.org/search.json?q=author:"{Author}" AND subject:({genres_selected}) AND NOT title:"{Title}"&fields=title,author_name,subject&limit=2&page=1')
    data = same_author_books.json()

    for i in range (0, len(data['docs'])):
        print(f"{data['docs'][i]['title']} by {Author}")


    same_genre_books = requests.get(f'https://openlibrary.org/search.json?q=subject:({genres_selected}) AND NOT author:"{Author}"&fields=title,author_name,subject&limit=3&page=1')
    data = same_genre_books.json()


    print(same_genre_books.status_code)
    for i in range (0, len(data['docs'])):
        print(f"{data['docs'][i]['title']} by {data['docs'][i]['author_name'][0]}")
    
    print("\n")