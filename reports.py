from fpdf import FPDF
import pandas as pd
import sqlite3
from database import get_connection

class Export:

    @staticmethod
    def export_products_pdf(file_name="products.pdf"):
        conn = get_connection()
        df = pd.read_sql_query("SELECT * FROM products", conn)
        conn.close()

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        for index, row in df.iterrows():
            pdf.cell(0, 10, txt=f"{row['id']} - {row['name']} - ${row['price']} - Stock: {row['stock']}", ln=True)
        pdf.output(file_name)

    @staticmethod
    def export_products_excel(file_name="products.xlsx"):
        conn = get_connection()
        df = pd.read_sql_query("SELECT * FROM products", conn)
        conn.close()
        df.to_excel(file_name, index=False)
