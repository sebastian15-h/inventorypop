import flet as ft
from database import get_connection
from models import Product, Category, Shipment
from reports import Export
from ui.components import input_text, input_number, input_email
import sqlite3

# ----------------- Productos -----------------
class ProductsPage:
    def __init__(self, page, main_page):
        self.page = page
        self.main_page = main_page

    def build(self):
        self.name = input_text("Nombre del producto")
        self.price = input_number("Precio")
        self.stock = input_number("Stock")
        self.category = input_text("Categoría")
        self.message = ft.Text("", color=ft.colors.RED)

        save_btn = ft.ElevatedButton("Guardar Producto", on_click=self.save_product)
        back_btn = ft.ElevatedButton("🔙 Volver al Dashboard", on_click=lambda e: self.main_page.navigate_dashboard())

        layout = ft.Column([
            ft.Text("Productos", size=24, weight="bold"),
            self.name, self.price, self.stock, self.category,
            save_btn, back_btn, self.message
        ], spacing=10)

        return layout

    def save_product(self, e):
        try:
            name = self.name.value
            price = float(self.price.value)
            stock = int(self.stock.value)
            category_name = self.category.value

            if not name or not category_name:
                self.message.value = "Nombre y categoría son obligatorios"
                self.page.update()
                return

            conn = get_connection()
            cursor = conn.cursor()

            # Agregar categoría si no existe
            cursor.execute("SELECT id FROM categories WHERE name=?", (category_name,))
            cat = cursor.fetchone()
            if cat:
                category_id = cat[0]
            else:
                cursor.execute("INSERT INTO categories (name) VALUES (?)", (category_name,))
                category_id = cursor.lastrowid

            cursor.execute("INSERT INTO products (name, price, stock, category_id) VALUES (?,?,?,?)",
                           (name, price, stock, category_id))
            conn.commit()
            conn.close()

            self.message.value = "Producto guardado correctamente!"
            self.page.update()
        except ValueError:
            self.message.value = "Precio y Stock deben ser números"
            self.page.update()

# ----------------- Categorías -----------------
class CategoriesPage:
    def __init__(self, page, main_page):
        self.page = page
        self.main_page = main_page

    def build(self):
        self.name = input_text("Nombre de la categoría")
        self.message = ft.Text("", color=ft.colors.RED)
        save_btn = ft.ElevatedButton("Guardar Categoría", on_click=self.save_category)
        back_btn = ft.ElevatedButton("🔙 Volver al Dashboard", on_click=lambda e: self.main_page.navigate_dashboard())

        layout = ft.Column([
            ft.Text("Categorías", size=24, weight="bold"),
            self.name, save_btn, back_btn, self.message
        ], spacing=10)

        return layout

    def save_category(self, e):
        name = self.name.value
        if not name:
            self.message.value = "Nombre obligatorio"
            self.page.update()
            return
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO categories (name) VALUES (?)", (name,))
            conn.commit()
            self.message.value = "Categoría guardada"
        except sqlite3.IntegrityError:
            self.message.value = "Categoría ya existe"
        conn.close()
        self.page.update()

# ----------------- Envíos -----------------
class ShipmentsPage:
    def __init__(self, page, main_page):
        self.page = page
        self.main_page = main_page

    def build(self):
        self.name = input_text("Nombre")
        self.email = input_email("Email")
        self.address = input_text("Dirección")
        self.phone = input_text("Teléfono")
        self.message = ft.Text("", color=ft.colors.RED)

        save_btn = ft.ElevatedButton("Guardar Envío", on_click=self.save_shipment)
        back_btn = ft.ElevatedButton("🔙 Volver al Dashboard", on_click=lambda e: self.main_page.navigate_dashboard())

        layout = ft.Column([
            ft.Text("Envíos", size=24, weight="bold"),
            self.name, self.email, self.address, self.phone,
            save_btn, back_btn, self.message
        ], spacing=10)

        return layout

    def save_shipment(self, e):
        if not self.name.value or not self.email.value or not self.address.value or not self.phone.value:
            self.message.value = "Todos los campos son obligatorios"
            self.page.update()
            return
        if "@" not in self.email.value or "." not in self.email.value:
            self.message.value = "Email inválido"
            self.page.update()
            return
        self.message.value = "Envío guardado correctamente!"
        self.page.update()
