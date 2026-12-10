
import pytest

from cart import calculate_total


def test_empty_cart_totals_zero():
    assert calculate_total([]) == 0


def test_one_product_price_times_quantity():
    items = [{"price": 2.5, "quantity": 4}]
    result = calculate_total(items)
    assert result == 10.0


def test_multiple_products_are_summed():
    items = [
        {"price": 2.5, "quantity": 4},
        {"price": 5.0, "quantity": 2}
    ]
    result = calculate_total(items)
    assert result == 20.0


def test_zero_quantity_contributes_zero():
    items = [{"price": 20.0, "quantity": 0}]
    assert calculate_total(items) == 0


def test_f5_discount_takes_10_percent_off():
    items = [{"price": 100.0, "quantity": 1}]
    result = calculate_total(items, discount_code="F5")
    assert result == 90.0


def test_free_shipping_from_50():
    items = [{"price": 50.0, "quantity": 1}]
    result = calculate_total(items, include_shipping=True)
    assert result == 50.0


def test_shipping_cost_below_50():
    items = [{"price": 30.0, "quantity": 1}]
    result = calculate_total(items, include_shipping=True)
    assert result == 34.99


def test_negative_quantity_raises_value_error():
    items = [{"price": 20.0, "quantity": -2}]

    with pytest.raises(ValueError):
        calculate_total(items)


def test_discount_is_applied_before_shipping():
    items = [{"price": 55.0, "quantity": 1}]
    result = calculate_total(
        items,
        discount_code="F5",
        include_shipping=True
    )
    assert result == 54.49
