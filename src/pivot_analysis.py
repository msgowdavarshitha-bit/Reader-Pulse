import pandas as pd


def pivot_authors_books(books):

    pivot = pd.pivot_table(
        books,
        values="book_id",
        index="authors",
        aggfunc="count"
    )

    pivot = pivot.rename(columns={"book_id": "number_of_books"})
    pivot = pivot.sort_values(by="number_of_books", ascending=False)

    return pivot


def pivot_authors_rating(books):

    pivot = pd.pivot_table(
        books,
        values="average_rating",
        index="authors",
        aggfunc="mean"
    )

    pivot = pivot.sort_values(by="average_rating", ascending=False)

    return pivot


def pivot_books_per_year(books):

    pivot = pd.pivot_table(
        books,
        values="book_id",
        index="original_publication_year",
        aggfunc="count"
    )

    pivot = pivot.rename(columns={"book_id": "books_published"})

    return pivot


def pivot_language(books):

    pivot = pd.pivot_table(
        books,
        values="book_id",
        index="language_code",
        aggfunc="count"
    )

    pivot = pivot.rename(columns={"book_id": "book_count"})

    return pivot


def pivot_rating_distribution(ratings):

    pivot = pd.pivot_table(
        ratings,
        values="book_id",
        index="rating",
        aggfunc="count"
    )

    pivot = pivot.rename(columns={"book_id": "rating_frequency"})

    return pivot


def pivot_rating_per_year(books):

    pivot = pd.pivot_table(
        books,
        values="average_rating",
        index="original_publication_year",
        aggfunc="mean"
    )

    return pivot


def pivot_top_users(ratings):

    pivot = pd.pivot_table(
        ratings,
        values="book_id",
        index="user_id",
        aggfunc="count"
    )

    pivot = pivot.rename(columns={"book_id": "reviews_count"})
    pivot = pivot.sort_values(by="reviews_count", ascending=False)

    return pivot


def pivot_tags(book_tags):

    pivot = pd.pivot_table(
        book_tags,
        values="count",
        index="tag_id",
        aggfunc="sum"
    )

    return pivot