import streamlit as st
import pandas as pd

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
    pivot_tags,
)


@st.cache_data(show_spinner=False)
def run_full_pipeline():
    books, ratings, tags, book_tags, to_read = load_data()
    books_clean = clean_books(books)
    merged_data = merge_books_ratings(books_clean, ratings)

    pivot_authors_books_df = pivot_authors_books(books)
    pivot_authors_rating_df = pivot_authors_rating(books)
    pivot_books_year_df = pivot_books_per_year(books)
    pivot_language_df = pivot_language(books)
    pivot_rating_dist_df = pivot_rating_distribution(ratings)
    pivot_rating_year_df = pivot_rating_per_year(books)
    pivot_top_users_df = pivot_top_users(ratings)
    pivot_tags_df = pivot_tags(book_tags)

    return {
        "books": books,
        "ratings": ratings,
        "tags": tags,
        "book_tags": book_tags,
        "to_read": to_read,
        "books_clean": books_clean,
        "merged_data": merged_data,
        "pivot_authors_books": pivot_authors_books_df,
        "pivot_authors_rating": pivot_authors_rating_df,
        "pivot_books_year": pivot_books_year_df,
        "pivot_language": pivot_language_df,
        "pivot_rating_dist": pivot_rating_dist_df,
        "pivot_rating_year": pivot_rating_year_df,
        "pivot_top_users": pivot_top_users_df,
        "pivot_tags": pivot_tags_df,
    }


def configure_page():
    st.set_page_config(
        page_title="Book Data Analysis",
        page_icon="📚",
        layout="wide",
    )

    custom_css = """
    <style>
        /* Global layout */
        body {
            background-color: #f3f4f6;
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        .main {
            background-color: #f9fafb;
        }

        /* Typography */
        h1, h2, h3 {
            font-weight: 600;
            letter-spacing: 0.02em;
            color: #111827;
        }

        h1 {
            font-size: 1.9rem;
        }

        h2 {
            font-size: 1.25rem;
        }

        /* Cards */
        .metric-card {
            background: #ffffff;
            border-radius: 12px;
            padding: 0.75rem 1rem;
            border: 1px solid #e5e7eb;
            box-shadow: 0 10px 25px rgba(15, 23, 42, 0.05);
        }

        .section-card {
            background: #ffffff;
            border-radius: 14px;
            padding: 1rem 1.25rem 1.25rem 1.25rem;
            margin-bottom: 1.25rem;
            border: 1px solid #e5e7eb;
            box-shadow: 0 12px 30px rgba(15, 23, 42, 0.06);
        }

        /* Tables */
        .dataframe tbody tr:hover {
            background-color: #eff6ff;
        }

        .dataframe th {
            background: #111827;
            color: #ffffff !important;
        }

        .dataframe td, .dataframe th {
            border-color: #e5e7eb !important;
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #0b1120;
            border-right: 1px solid #111827;
        }

        [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
            color: #e5e7eb;
        }

        [data-testid="stSidebar"] .stMarkdown p, 
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span {
            color: #cbd5f5;
        }

        /* Header chip */
        .pill {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            padding: 0.18rem 0.6rem;
            border-radius: 999px;
            font-size: 0.7rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            background: #0f172a;
            color: #e5e7eb;
        }
    </style>
    """

    st.markdown(custom_css, unsafe_allow_html=True)


def header_section(metrics):
    st.markdown(
        """
        <div style="display:flex;flex-direction:column;gap:0.35rem;margin-bottom:0.75rem;">
            <div class="pill" style="align-self:flex-start;">
                <span>Book analytics overview</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.title("Book Data Analysis Dashboard")
    st.markdown(
        """
        Gain a clear, visual overview of your book dataset — from prolific authors and
        average ratings to language diversity, yearly trends, and the most active readers.
        """,
    )

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        with st.container():
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.caption("Total Books")
            st.metric(label="", value=f"{metrics['total_books']:,}")
            st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        with st.container():
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.caption("Total Ratings")
            st.metric(label="", value=f"{metrics['total_ratings']:,}")
            st.markdown("</div>", unsafe_allow_html=True)
    with col3:
        with st.container():
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.caption("Distinct Authors")
            st.metric(label="", value=f"{metrics['authors_count']:,}")
            st.markdown("</div>", unsafe_allow_html=True)
    with col4:
        with st.container():
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.caption("Languages")
            st.metric(label="", value=f"{metrics['language_count']:,}")
            st.markdown("</div>", unsafe_allow_html=True)


def get_high_level_metrics(data):
    books = data["books"]
    ratings = data["ratings"]

    total_books = len(books.index)
    total_ratings = len(ratings.index)
    authors_count = books["authors"].nunique()
    language_count = books["language_code"].nunique()

    return {
        "total_books": total_books,
        "total_ratings": total_ratings,
        "authors_count": authors_count,
        "language_count": language_count,
    }


def authors_section(data):
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Authors Overview")
    st.markdown(
        "Explore which authors are the most prolific and which ones achieve the highest average ratings."
    )

    col1, col2 = st.columns(2)
    pivot_authors_books_df = data["pivot_authors_books"].reset_index().head(15)
    pivot_authors_rating_df = data["pivot_authors_rating"].reset_index().head(15)

    with col1:
        st.markdown("##### Authors with Most Books")
        st.bar_chart(
            pivot_authors_books_df.set_index("authors")["number_of_books"],
            height=320,
        )
        st.dataframe(
            pivot_authors_books_df,
            use_container_width=True,
            hide_index=True,
        )

    with col2:
        st.markdown("##### Highest Rated Authors")
        st.bar_chart(
            pivot_authors_rating_df.set_index("authors")["average_rating"],
            height=320,
        )
        st.dataframe(
            pivot_authors_rating_df.style.format({"average_rating": "{:.2f}"}),
            use_container_width=True,
            hide_index=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def time_and_language_section(data):
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Publication Trends & Languages")
    st.markdown(
        "See how publishing has evolved over the years and which languages dominate your collection."
    )

    col1, col2 = st.columns(2)
    pivot_books_year_df = data["pivot_books_year"].reset_index()
    pivot_language_df = data["pivot_language"].reset_index()

    with col1:
        st.markdown("##### Books Published Per Year")
        year_df = pivot_books_year_df[
            pivot_books_year_df["original_publication_year"].between(1900, 2025)
        ]
        st.line_chart(
            year_df.set_index("original_publication_year")["books_published"],
            height=320,
        )
        st.dataframe(
            year_df.sort_values("books_published", ascending=False).head(20),
            use_container_width=True,
            hide_index=True,
        )

    with col2:
        st.markdown("##### Books by Language")
        top_lang = pivot_language_df.sort_values(
            "book_count", ascending=False
        ).head(15)
        st.bar_chart(
            top_lang.set_index("language_code")["book_count"],
            height=320,
        )
        st.dataframe(
            top_lang,
            use_container_width=True,
            hide_index=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def ratings_and_users_section(data):
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Ratings & Top Users")
    st.markdown(
        "Understand how ratings are distributed and who your most engaged readers are."
    )

    col1, col2 = st.columns(2)
    rating_dist_df = data["pivot_rating_dist"].reset_index()
    rating_year_df = data["pivot_rating_year"].reset_index()
    top_users_df = data["pivot_top_users"].reset_index().head(20)

    with col1:
        st.markdown("##### Rating Distribution")
        st.bar_chart(
            rating_dist_df.set_index("rating")["rating_frequency"],
            height=280,
        )

        st.markdown("##### Average Rating Per Year")
        year_df = rating_year_df[
            rating_year_df["original_publication_year"].between(1900, 2025)
        ]
        st.line_chart(
            year_df.set_index("original_publication_year")["average_rating"],
            height=280,
        )

    with col2:
        st.markdown("##### Top Users by Reviews")
        st.bar_chart(
            top_users_df.set_index("user_id")["reviews_count"],
            height=320,
        )
        st.dataframe(
            top_users_df,
            use_container_width=True,
            hide_index=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def tags_section(data):
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Most Used Tags")
    st.markdown(
        "Explore which tags are applied most frequently across your catalog."
    )

    tags_df = data["pivot_tags"].reset_index().sort_values(
        "count", ascending=False
    )
    top_tags_df = tags_df.head(30)

    st.bar_chart(
        top_tags_df.set_index("tag_id")["count"],
        height=340,
    )
    st.dataframe(
        top_tags_df,
        use_container_width=True,
        hide_index=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)


def sidebar_content(data):
    with st.sidebar:
        st.markdown("### Navigation")
        st.markdown(
            """
            Use the main view to explore high-level insights.
            Scroll to reveal each analytic section.
            """
        )

        st.markdown("---")
        st.markdown("### Dataset Snapshots")

        sample_choice = st.selectbox(
            "Quick peek at raw data",
            (
                "Books (raw)",
                "Ratings (raw)",
                "Tags (raw)",
                "Book Tags (raw)",
                "To Read (raw)",
                "Books (cleaned)",
            ),
        )

        if sample_choice == "Books (raw)":
            df = data["books"].head(50)
        elif sample_choice == "Ratings (raw)":
            df = data["ratings"].head(50)
        elif sample_choice == "Tags (raw)":
            df = data["tags"].head(50)
        elif sample_choice == "Book Tags (raw)":
            df = data["book_tags"].head(50)
        elif sample_choice == "To Read (raw)":
            df = data["to_read"].head(50)
        else:
            df = data["books_clean"].head(50)

        st.dataframe(df, use_container_width=True, hide_index=True)

        st.markdown("---")
        st.markdown("### Export")

        export_df = st.selectbox(
            "Download a table as CSV",
            (
                "Authors with Most Books",
                "Highest Rated Authors",
                "Books Per Year",
                "Books by Language",
                "Rating Distribution",
                "Average Rating Per Year",
                "Top Users by Reviews",
                "Most Used Tags",
            ),
        )

        if export_df == "Authors with Most Books":
            df_to_export = data["pivot_authors_books"]
            file_name = "pivot_authors_books.csv"
        elif export_df == "Highest Rated Authors":
            df_to_export = data["pivot_authors_rating"]
            file_name = "pivot_authors_rating.csv"
        elif export_df == "Books Per Year":
            df_to_export = data["pivot_books_year"]
            file_name = "pivot_books_per_year.csv"
        elif export_df == "Books by Language":
            df_to_export = data["pivot_language"]
            file_name = "pivot_language.csv"
        elif export_df == "Rating Distribution":
            df_to_export = data["pivot_rating_dist"]
            file_name = "pivot_rating_distribution.csv"
        elif export_df == "Average Rating Per Year":
            df_to_export = data["pivot_rating_year"]
            file_name = "pivot_rating_per_year.csv"
        elif export_df == "Top Users by Reviews":
            df_to_export = data["pivot_top_users"]
            file_name = "pivot_top_users.csv"
        else:
            df_to_export = data["pivot_tags"]
            file_name = "pivot_tags.csv"

        st.download_button(
            label="Download selected table",
            data=df_to_export.to_csv().encode("utf-8"),
            file_name=file_name,
            mime="text/csv",
            use_container_width=True,
        )


def main():
    configure_page()

    with st.spinner("Running data pipeline and preparing your dashboard..."):
        data = run_full_pipeline()

    metrics = get_high_level_metrics(data)
    sidebar_content(data)
    header_section(metrics)

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Authors", "Trends & Languages", "Ratings & Users", "Tags"]
    )

    with tab1:
        authors_section(data)
    with tab2:
        time_and_language_section(data)
    with tab3:
        ratings_and_users_section(data)
    with tab4:
        tags_section(data)


if __name__ == "__main__":
    main()

