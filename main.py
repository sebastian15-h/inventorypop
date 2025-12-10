import flet as ft
from database import initialize_db
from ui.screens import ProductsPage, CategoriesPage, ShipmentsPage

class InventorySystem:
    def __init__(self, page):
        self.page = page
        self.page.title = "Sistema de Inventario"
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.update()
        self.main_container = ft.Column()
        self.page.add(self.main_container)
        initialize_db()

        # Inicializamos las páginas
        self.products_page = ProductsPage(self.page, self)
        self.categories_page = CategoriesPage(self.page, self)
        self.shipments_page = ShipmentsPage(self.page, self)

        # Botón cambiar tema
        theme_btn = ft.ElevatedButton("Cambiar tema", on_click=self.toggle_theme)
        self.page.overlay.append(theme_btn)
        self.page.update()

        # Mostramos dashboard
        self.navigate_dashboard()

    def toggle_theme(self, e):
        if self.page.theme_mode == ft.ThemeMode.LIGHT:
            self.page.theme_mode = ft.ThemeMode.DARK
        else:
            self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.update()

    def navigate_dashboard(self):
        self.main_container.controls.clear()
        title = ft.Text("Sistema de Inventario", size=36, weight="bold", color=ft.colors.BLUE_GREY_900)

        cards = ft.Row([
            self.card("Productos", self.products_page.build, ft.colors.BLUE_300),
            self.card("Categorías", self.categories_page.build, ft.colors.GREEN_300),
            self.card("Envíos", self.shipments_page.build, ft.colors.ORANGE_300)
        ], alignment=ft.MainAxisAlignment.CENTER, spacing=50)

        self.main_container.controls = [title, ft.Divider(height=30), cards]
        self.page.update()

    def card(self, name, func, color):
        return ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Text(name, size=24, weight="bold"),
                    ft.ElevatedButton(f"Ir a {name}", on_click=lambda e: self.navigate_page(func))
                ], alignment=ft.MainAxisAlignment.CENTER),
                padding=20,
                width=220,
                height=180,
                bgcolor=color,
                alignment=ft.alignment.center
            ),
            elevation=5,
            shape=ft.RoundedRectangleBorder(radius=15)
        )

    def navigate_page(self, func):
        self.main_container.controls.clear()
        self.main_container.controls.append(func())
        self.page.update()

def main(page: ft.Page):
    InventorySystem(page)

ft.app(target=main, view=ft.WEB_BROWSER)
