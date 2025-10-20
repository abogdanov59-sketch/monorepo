import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    with webdriver.Chrome(options=options) as drv:
        yield drv


@pytest.mark.smoke
@pytest.mark.parametrize("path", ["/", "/healthz"])
def test_service_responds(driver, base_url, path):
    driver.get((os.environ.get("TARGET_URL") or base_url) + path)
    assert driver.title != "Error", "Expected a page title distinct from generic error"


@pytest.mark.regression
def test_vue_root_element_present(driver, base_url):
    driver.get(os.environ.get("TARGET_URL") or base_url)
    app_root = driver.find_elements(By.ID, "app")
    assert app_root, "Vue root element should be present"
