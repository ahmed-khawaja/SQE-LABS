import pytest
from selenium import webdriver
from datetime import datetime

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    driver.quit()

def test_google(driver):
    driver.get("https://www.google.com")

    try:
        assert "Google" in driver.title
    except AssertionError:
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        driver.save_screenshot(f"failure_{timestamp}.png")
        raise


def test_demoqa(driver):
    driver.get("https://demoqa.com")

    try:
        assert "WrongTitle" in driver.title
    except AssertionError:
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        driver.save_screenshot(f"failure_{timestamp}.png")
        raise