from dataclasses import dataclass

@dataclass
class Category:
    id: int = None
    name: str = ""

@dataclass
class Product:
    id: int = None
    name: str = ""
    price: float = 0.0
    stock: int = 0
    category_id: int = None

@dataclass
class Shipment:
    id: int = None
    name: str = ""
    email: str = ""
    address: str = ""
    phone: str = ""
