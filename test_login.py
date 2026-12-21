import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=options)

    yield browser

    browser.quit()


@pytest.mark.parametrize(
    "username,password,expected",
    [
        ("tomsmith", "SuperSecretPassword!", True),
        ("tomsmith", "WrongPassword", False),
        ("wronguser", "SuperSecretPassword!", False),
        ("", "", False)
    ],
    ids=[
        "valid_credentials",
        "invalid_password",
        "invalid_username",
        "empty_credentials"
    ]
)
def test_login(driver, username, password, expected):

    driver.get("https://the-internet.herokuapp.com/login")

    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)

    button = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    button.click()

    expected_page = "/secure" if expected else "/login"

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.url_to_be(
            "https://the-internet.herokuapp.com" + expected_page
        )
    )

    if expected:
        wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "a[href='/logout']")
            )
        )
    else:
        wait.until(
            EC.visibility_of_element_located((By.ID, "username"))
        )

    assert driver.current_url.endswith(expected_page)
