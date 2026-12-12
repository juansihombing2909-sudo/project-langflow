"""
Simple Inventory & Order Calculator
Digunakan sebagai contoh repository untuk pengujian analisis kode di Langflow.
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Product:
    sku: str
    name: str
    price: float
    stock: int


class InventoryManager:
    def __init__(self) -> None:
        self.products: Dict[str, Product] = {}

    def add_product(self, sku: str, name: str, price: float, stock: int) -> None:
        """Menambahkan produk baru ke dalam inventaris."""
        if price < 0 or stock < 0:
            raise ValueError("Harga dan stok tidak boleh bernilai negatif.")
        self.products[sku] = Product(sku=sku, name=name, price=price, stock=stock)

    def update_stock(self, sku: str, quantity_change: int) -> int:
        """Memperbarui jumlah stok produk (positif untuk tambah, negatif untuk kurangi)."""
        if sku not in self.products:
            raise KeyError(f"Produk dengan SKU '{sku}' tidak ditemukan.")
        self.products[sku].stock += quantity_change
        return self.products[sku].stock

    def calculate_order_total(self, cart: List[Dict[str, int]]) -> Dict[str, float]:
        """
        Menghitung total belanja beserta diskon bertingkat:
        - Total >= 500.000 : diskon 10%
        - Total >= 200.000 : diskon 5%
        - Di bawah 200.000 : tidak ada diskon
        """
        subtotal = 0.0

        for item in cart:
            sku = item["sku"]
            qty = item["qty"]

            if sku not in self.products:
                raise KeyError(f"Produk '{sku}' tidak tersedia.")

            product = self.products[sku]
            if product.stock < qty:
                raise ValueError(f"Stok tidak cukup untuk '{product.name}'.")

            subtotal += product.price * qty

        discount_rate = 0.0
        if subtotal >= 500_000:
            discount_rate = 0.10
        elif subtotal >= 200_000:
            discount_rate = 0.05

        discount_amount = subtotal * discount_rate
        final_total = subtotal - discount_amount

        return {
            "subtotal": subtotal,
            "discount_rate": discount_rate,
            "discount_amount": discount_amount,
            "final_total": final_total,
        }


if __name__ == "__main__":
    manager = InventoryManager()
    manager.add_product("KB01", "Mechanical Keyboard", 350_000, 10)
    manager.add_product("MS02", "Wireless Mouse", 175_000, 15)

    sample_cart = [
        {"sku": "KB01", "qty": 1},
        {"sku": "MS02", "qty": 1},
    ]

    summary = manager.calculate_order_total(sample_cart)
    print("Ringkasan Pesanan:", summary)
