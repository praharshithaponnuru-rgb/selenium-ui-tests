import pytest


def start_checkout(logged_in, *product_ids):
    for product_id in product_ids:
        logged_in.add_to_cart(product_id)
    return logged_in.open_cart().checkout()


@pytest.mark.smoke
def test_end_to_end_purchase(logged_in):
    checkout = start_checkout(logged_in, "sauce-labs-backpack")
    checkout.fill_information("Test", "User", "76131")
    checkout.finish()
    assert checkout.confirmation_text() == "Thank you for your order!"


def test_item_total_is_sum_of_prices(logged_in):
    checkout = start_checkout(logged_in, "sauce-labs-backpack", "sauce-labs-bike-light")
    checkout.fill_information("Test", "User", "76131")
    assert checkout.item_total() == pytest.approx(sum(checkout.item_prices()))


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "User", "76131", "First Name is required"),
        ("Test", "", "76131", "Last Name is required"),
        ("Test", "User", "", "Postal Code is required"),
    ],
    ids=["missing_first_name", "missing_last_name", "missing_postal_code"],
)
def test_checkout_form_validation(logged_in, first_name, last_name, postal_code, expected_error):
    checkout = start_checkout(logged_in, "sauce-labs-backpack")
    checkout.fill_information(first_name, last_name, postal_code)
    assert expected_error in checkout.error_message()
