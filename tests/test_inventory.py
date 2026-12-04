import pytest

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


@pytest.mark.smoke
def test_product_page_shows_six_products(logged_in):
    assert logged_in.item_count() == 6


@pytest.mark.parametrize(
    "sort_value, key, descending",
    [
        ("az", "name", False),
        ("za", "name", True),
        ("lohi", "price", False),
        ("hilo", "price", True),
    ],
    ids=["name_a_to_z", "name_z_to_a", "price_low_to_high", "price_high_to_low"],
)
def test_sorting(logged_in, sort_value, key, descending):
    logged_in.sort_by(sort_value)
    values = logged_in.item_names() if key == "name" else logged_in.item_prices()
    assert values == sorted(values, reverse=descending)


def test_cart_badge_counts_added_and_removed_items(logged_in):
    assert logged_in.cart_count() == 0

    logged_in.add_to_cart(BACKPACK)
    logged_in.add_to_cart(BIKE_LIGHT)
    assert logged_in.cart_count() == 2

    logged_in.remove_from_cart(BACKPACK)
    assert logged_in.cart_count() == 1


def test_cart_lists_the_added_product(logged_in):
    logged_in.add_to_cart(BACKPACK)
    cart = logged_in.open_cart()
    assert cart.item_names() == ["Sauce Labs Backpack"]
