from playwright.sync_api import Page, expect
from pytest_bdd import scenarios, given, when, then, parsers

# Link the feature file to this test module
scenarios("../../features/first_testcase.feature")

@given("the user is on the login page")
def navigate_to_login(page: Page):
    page.goto("https://www.saucedemo.com/")

@when(parsers.parse('the user logs in with "{username}" and "{password}"'))
def submit_credentials(page: Page, username: str, password: str):
    page.get_by_placeholder("Username").fill("standard_user")
    page.locator("#password").fill(password)
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

@then(parsers.parse('the user should see the welcome message "{message}"'))
def verify_welcome_message(page: Page, message: str):
    assert page.title() == "Swag Labs", "Expected page title to be 'Swag Labs' but got '{page.title()}'"