import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver


def test_login_success(driver):
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/login")

    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    success_text = wait.until(
        EC.visibility_of_element_located((By.TAG_NAME, "h2"))
    )
    driver.implicitly_wait(10)

    assert success_text.text == "Secure Area"


def test_login_fail(driver):
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/login")

    driver.find_element(By.ID, "username").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    error_message = wait.until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )
    driver.implicitly_wait(10)

    assert "Your username is invalid!" in error_message.text
