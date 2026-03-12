import pandas as pd

def load_data():
    books = pd.read_csv("data/books.csv")
    ratings = pd.read_csv("data/ratings.csv")
    tags = pd.read_csv("data/tags.csv")
    book_tags = pd.read_csv("data/book_tags.csv")
    to_read = pd.read_csv("data/to_read.csv")

    return books, ratings, tags, book_tags, to_read