from pages.login_page import LoginPage


def test_login(setup):


    driver = setup

    driver.get("https://practicetestautomation.com/practice-test-login/")

    page = LoginPage()

    page.login(driver, "student", "Password123")

    assert "Logged In Successfully" in driver.title
    print("Validated title successfully after login : ", driver.title)

