import pandas as pd

def merge_books_ratings(books_clean, ratings):

    merged_data = pd.merge(books_clean, ratings, on="book_id")

    return merged_data