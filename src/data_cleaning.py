def clean_books(books):

    books = books.drop_duplicates()

    books['original_title'] = books['original_title'].fillna("Unknown")
    books['language_code'] = books['language_code'].fillna("Unknown")

    books_clean = books[['book_id','title','authors','average_rating','ratings_count']]

    return books_clean