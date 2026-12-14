import pytest
from playwright.sync_api import expect

from tests.e2e.test_bread import login, add_calculation


@pytest.mark.e2e
def test_statistics_dashboard(page, fastapi_server):
    login(page)

    expect(page.locator("#stats-total")).to_have_text("0")

    add_calculation(page, 10, 5, "add")

    expect(page.locator("#stats-total")).to_have_text("1")
    expect(page.locator("#stats-average")).to_have_text("15.00")
    expect(page.locator("#stats-most-used")).to_have_text("add")
    expect(page.locator("#stats-add")).to_have_text("1")
    expect(page.locator("#stats-unique")).to_have_text("1")


@pytest.mark.e2e
def test_statistics_persistence(page, fastapi_server):
    login(page)

    add_calculation(page, 10, 5, "add")

    expect(page.locator("#stats-total")).to_have_text("1")

    page.reload()

    expect(page.locator("#stats-total")).to_have_text("1")
    expect(page.locator("#stats-average")).to_have_text("15.00")


@pytest.mark.e2e
def test_statistics_after_edit(page, fastapi_server):
    login(page)

    add_calculation(page, 10, 5, "add")

    expect(page.locator("#stats-average")).to_have_text("15.00")

    page.get_by_role(
        "button", name="Edit", exact=True
    ).click()

    page.fill("#a", "20")
    page.fill("#b", "5")
    page.select_option("#type", "multiply")
    page.click("#save-button")

    expect(page.locator("#stats-total")).to_have_text("1")
    expect(page.locator("#stats-average")).to_have_text("100.00")
    expect(page.locator("#stats-most-used")).to_have_text("multiply")
    expect(page.locator("#stats-add")).to_have_text("0")
    expect(page.locator("#stats-multiply")).to_have_text("1")


@pytest.mark.e2e
def test_statistics_after_delete(page, fastapi_server):
    login(page)

    add_calculation(page, 10, 5, "add")

    expect(page.locator("#stats-total")).to_have_text("1")

    page.get_by_role(
        "button", name="Delete", exact=True
    ).click()

    expect(page.locator("#stats-total")).to_have_text("0")
    expect(page.locator("#stats-average")).to_have_text("N/A")
    expect(page.locator("#stats-most-used")).to_have_text("N/A")
    expect(page.locator("#stats-unique")).to_have_text("0")
    expect(page.locator("#stats-add")).to_have_text("0")