import flet as ft

def input_text(label, width=250):
    return ft.TextField(label=label, width=width)

def input_number(label, width=250):
    return ft.TextField(label=label, width=width, keyboard_type=ft.KeyboardType.NUMBER)

def input_email(label, width=250):
    return ft.TextField(label=label, width=width, keyboard_type=ft.KeyboardType.EMAIL)
