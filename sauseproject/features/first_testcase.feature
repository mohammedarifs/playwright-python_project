Feature: User Login
  Scenario: Successful login with valid credentials
    Given the user is on the login page
    When the user logs in with "tomsmith" and "SuperSecretPassword!"
    Then the user should see the welcome message "You logged into a secure area!"