"""Punto de entrada: demuestra el uso del sistema de descuentos."""

from app.discount_system import DiscountSystem


def main():
    ds = DiscountSystem()

    scenarios = [
        ("regular", 50),
        ("regular", 250),
        ("vip", 150),
        ("vip", 600),
        ("employee", 80),
        ("employee", 550),
    ]

    print(f"{'Cliente':<12} {'Monto':>8}  {'Descuento':>10}  {'Ahorro':>8}  {'Final':>8}")
    print("-" * 55)
    for customer, amount in scenarios:
        rate = ds.get_discount_rate(customer, amount)
        saved = ds.get_discount_amount(customer, amount)
        final = ds.calculate_final_price(customer, amount)
        print(f"{customer:<12} ${amount:>7.2f}  {rate * 100:>9.1f}%  ${saved:>7.2f}  ${final:>7.2f}")


if __name__ == "__main__":
    main()
