"""
Sistema de descuentos para una tienda online.
Aplica descuentos según el tipo de cliente y el monto de la compra.
"""


class DiscountSystem:
    """Gestiona el cálculo de descuentos para una tienda online."""

    VALID_CUSTOMER_TYPES = {"regular", "vip", "employee"}

    DISCOUNT_RATES = {
        "regular": 0.00,
        "vip": 0.15,
        "employee": 0.25,
    }

    # Descuento adicional por volumen (monto de compra)
    VOLUME_THRESHOLDS = [
        (500, 0.10),   # >= $500 → 10% adicional
        (200, 0.05),   # >= $200 → 5% adicional
        (100, 0.02),   # >= $100 → 2% adicional
    ]

    def get_discount_rate(self, customer_type: str, amount: float) -> float:
        """
        Devuelve la tasa de descuento total (entre 0.0 y 1.0).

        Combina descuento por tipo de cliente + descuento por volumen.
        El descuento total nunca supera el 50%.
        """
        if not isinstance(customer_type, str):
            raise TypeError("El tipo de cliente debe ser una cadena de texto.")

        customer_type = customer_type.lower().strip()

        if customer_type not in self.VALID_CUSTOMER_TYPES:
            raise ValueError(
                f"Tipo de cliente inválido: '{customer_type}'. "
                f"Opciones válidas: {self.VALID_CUSTOMER_TYPES}"
            )

        if not isinstance(amount, (int, float)):
            raise TypeError("El monto debe ser numérico.")

        if amount < 0:
            raise ValueError("El monto no puede ser negativo.")

        base_rate = self.DISCOUNT_RATES[customer_type]

        volume_rate = 0.0
        for threshold, rate in self.VOLUME_THRESHOLDS:
            if amount >= threshold:
                volume_rate = rate
                break

        total_rate = min(base_rate + volume_rate, 0.50)
        return round(total_rate, 4)

    def calculate_final_price(self, customer_type: str, amount: float) -> float:
        """Devuelve el precio final después de aplicar el descuento."""
        rate = self.get_discount_rate(customer_type, amount)
        final = amount * (1 - rate)
        return round(final, 2)

    def get_discount_amount(self, customer_type: str, amount: float) -> float:
        """Devuelve el monto ahorrado por el descuento."""
        rate = self.get_discount_rate(customer_type, amount)
        return round(amount * rate, 2)
