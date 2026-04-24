"""
Tests automatizados para el sistema de descuentos.

Escenario de prueba:
    Una tienda online aplica descuentos según el tipo de cliente (regular, vip,
    employee) y el monto de la compra (descuento por volumen a partir de $100,
    $200 y $500). El descuento total nunca supera el 50%.

Casos de prueba definidos:
    TC-01  Cliente regular, compra < $100       → sin descuento (0%)
    TC-02  Cliente vip, compra $150             → 15% (solo por tipo)
    TC-03  Cliente employee, compra $600        → 25% + 10% volumen = 35%
    TC-04  Tipo de cliente inválido             → ValueError
    TC-05  Monto negativo                       → ValueError
    TC-06  Monto exactamente en umbral $100     → 2% volumen (cliente regular)
    TC-07  Descuento no supera el 50%           → cap en 50%
    TC-08  Monto cero                           → precio final = 0
    TC-09  Tipo de cliente con mayúsculas/espacios → funciona igual
    TC-10  Tipo de cliente no string            → TypeError
"""

import pytest
from app.discount_system import DiscountSystem


@pytest.fixture
def ds():
    """Fixture que provee una instancia limpia de DiscountSystem."""
    return DiscountSystem()


# ---------------------------------------------------------------------------
# Casos exitosos (happy path)
# ---------------------------------------------------------------------------

class TestSuccessCases:
    """TC-01 a TC-03: flujos normales esperados."""

    def test_tc01_regular_no_discount(self, ds):
        """TC-01: cliente regular con compra < $100 no obtiene descuento."""
        rate = ds.get_discount_rate("regular", 50)
        assert rate == 0.0
        assert ds.calculate_final_price("regular", 50) == 50.0

    def test_tc02_vip_base_discount(self, ds):
        """TC-02: cliente vip con $150 recibe 15% (tipo) + 2% (volumen ≥$100) = 17%."""
        rate = ds.get_discount_rate("vip", 150)
        assert rate == 0.17
        assert ds.calculate_final_price("vip", 150) == 124.50

    def test_tc03_employee_combined_discount(self, ds):
        """TC-03: empleado con $600 combina 25% (tipo) + 10% (volumen) = 35%."""
        rate = ds.get_discount_rate("employee", 600)
        assert rate == 0.35
        assert ds.calculate_final_price("employee", 600) == 390.0
        assert ds.get_discount_amount("employee", 600) == 210.0


# ---------------------------------------------------------------------------
# Casos de error
# ---------------------------------------------------------------------------

class TestErrorCases:
    """TC-04 y TC-05: entradas inválidas deben lanzar excepciones."""

    def test_tc04_invalid_customer_type_raises_value_error(self, ds):
        """TC-04: tipo de cliente desconocido → ValueError."""
        with pytest.raises(ValueError, match="Tipo de cliente inválido"):
            ds.get_discount_rate("premium", 100)

    def test_tc05_negative_amount_raises_value_error(self, ds):
        """TC-05: monto negativo → ValueError."""
        with pytest.raises(ValueError, match="negativo"):
            ds.get_discount_rate("regular", -10)

    def test_tc10_non_string_customer_type_raises_type_error(self, ds):
        """TC-10: tipo de cliente no string → TypeError."""
        with pytest.raises(TypeError):
            ds.get_discount_rate(123, 100)


# ---------------------------------------------------------------------------
# Casos borde (edge cases)
# ---------------------------------------------------------------------------

class TestEdgeCases:
    """TC-06 a TC-09: condiciones límite del sistema."""

    def test_tc06_amount_exactly_at_threshold_100(self, ds):
        """TC-06: monto exactamente en $100 activa el 2% de volumen."""
        rate = ds.get_discount_rate("regular", 100)
        assert rate == 0.02
        assert ds.calculate_final_price("regular", 100) == 98.0

    def test_tc07_discount_capped_at_50_percent(self, ds):
        """TC-07: descuento total nunca supera 50% aunque la suma sea mayor."""
        # Forzamos un escenario hipotético usando monkeypatching de DISCOUNT_RATES
        ds.DISCOUNT_RATES = {"employee": 0.45}
        ds.VALID_CUSTOMER_TYPES = {"employee"}
        rate = ds.get_discount_rate("employee", 600)   # +10% volumen = 55% → cap 50%
        assert rate == 0.50

    def test_tc08_zero_amount(self, ds):
        """TC-08: monto cero → precio final es 0."""
        final = ds.calculate_final_price("vip", 0)
        assert final == 0.0

    def test_tc09_customer_type_case_insensitive(self, ds):
        """TC-09: tipo de cliente con mayúsculas y espacios es normalizado."""
        rate_lower = ds.get_discount_rate("vip", 50)
        rate_upper = ds.get_discount_rate("  VIP  ", 50)
        assert rate_lower == rate_upper

    def test_volume_threshold_200(self, ds):
        """Umbral $200 activa el 5% adicional para cliente regular."""
        rate = ds.get_discount_rate("regular", 200)
        assert rate == 0.05

    def test_volume_threshold_500(self, ds):
        """Umbral $500 activa el 10% adicional para cliente regular."""
        rate = ds.get_discount_rate("regular", 500)
        assert rate == 0.10

    def test_vip_with_volume_500(self, ds):
        """Cliente vip con $500: 15% tipo + 10% volumen = 25%."""
        rate = ds.get_discount_rate("vip", 500)
        assert rate == 0.25
