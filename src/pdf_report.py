from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet


def save_pivot_tables_to_pdf(
    pivot_author,
    pivot_books,
    pivot_year,
    pivot_users,
    pivot_tags
):

    pdf = SimpleDocTemplate("output/pivot_analysis_report.pdf")

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("Book Dataset Pivot Analysis Report", styles["Title"]))
    elements.append(Spacer(1, 20))

    def add_table(title, dataframe):
        elements.append(Paragraph(title, styles["Heading2"]))
        data = [list(dataframe.reset_index().columns)] + dataframe.reset_index().values.tolist()
        table = Table(data)
        elements.append(table)
        elements.append(Spacer(1, 20))

    add_table("Top Authors by Rating", pivot_author.head())
    add_table("Most Popular Books", pivot_books.head())
    add_table("Average Rating by Year", pivot_year.head())
    add_table("User Rating Summary", pivot_users.head())
    add_table("Tag Usage Summary", pivot_tags.head())

    pdf.build(elements)