from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

options = Options()
options.add_argument("--headless")

os.makedirs("screenshots", exist_ok=True)

test_cases = [
    ("TC001", "tomsmith", "SuperSecretPassword!", True),
    ("TC002", "tomsmith", "WrongPassword", False),
    ("TC003", "wronguser", "SuperSecretPassword!", False),
    ("TC004", "", "", False)
]

passed = 0
failed = 0

for test_id, username, password, expected in test_cases:

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 15)

    try:
        driver.get("https://the-internet.herokuapp.com/login")

        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)

        button = driver.find_element(
            By.CSS_SELECTOR, "button[type='submit']"
        )

        button.click()

        wait.until(
            EC.staleness_of(button)
        )

        actual = driver.current_url.endswith("/secure")

        assert actual == expected, "Unexpected login result"

        if not expected:
            assert driver.current_url.endswith("/login")

        print(f"{test_id}: PASSED")
        passed += 1

    except Exception as e:
        print(f"{test_id}: FAILED - {type(e).__name__}")

        driver.save_screenshot(
            f"screenshots/{test_id}_failed.png"
        )

        failed += 1

    finally:
        driver.quit()

print("\n===== TEST REPORT =====")
print(f"Total tests: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Pass rate: {passed / len(test_cases) * 100:.0f}%")
