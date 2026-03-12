from src.data_loading import load_data
from src.data_cleaning import clean_books
from src.data_manipulation import merge_books_ratings
from src.pivot_analysis import (
    pivot_authors_books,
    pivot_authors_rating,
    pivot_books_per_year,
    pivot_language,
    pivot_rating_distribution,
    pivot_rating_per_year,
    pivot_top_users,
    pivot_tags
)

# Load data
books, ratings, tags, book_tags, to_read = load_data()

# Clean books
books_clean = clean_books(books)

# Merge
merged_data = merge_books_ratings(books_clean, ratings)

# Pivot tables
pivot_authors_books_df = pivot_authors_books(books)
pivot_authors_rating_df = pivot_authors_rating(books)
pivot_books_year_df = pivot_books_per_year(books)
pivot_language_df = pivot_language(books)
pivot_rating_dist_df = pivot_rating_distribution(ratings)
pivot_rating_year_df = pivot_rating_per_year(books)
pivot_top_users_df = pivot_top_users(ratings)
pivot_tags_df = pivot_tags(book_tags)


print("===="*30)
print("\nAuthors with Most Books\n")
print(pivot_authors_books_df.head())
print("===="*30)

print("\nHighest Rated Authors\n")
print(pivot_authors_rating_df.head())
print("===="*30)

print("\nBooks Published Per Year\n")
print(pivot_books_year_df.head())
print("===="*30)

print("\nBooks by Language\n")
print(pivot_language_df.head())
print("===="*30)

print("\nRating Distribution\n")
print(pivot_rating_dist_df.head())
print("===="*30)

print("\nAverage Rating Per Year\n")
print(pivot_rating_year_df.head())
print("===="*30)

print("\nTop Users by Reviews\n")
print(pivot_top_users_df.head())
print("===="*30)

print("\nMost Used Tags\n")
print(pivot_tags_df.head())
print("===="*30)

print("\nAnalysis completed successfully\n")