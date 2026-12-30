
from playwright.sync_api import Page, expect


def test_playwright_website(page: Page):

    # Open the website
    page.goto("https://playwright.dev/")

    # Verify the page title
    expect(page).to_have_title(
        "Fast and reliable end-to-end testing for modern web apps"
    )

    # Print the page title
    print(page.title())

 