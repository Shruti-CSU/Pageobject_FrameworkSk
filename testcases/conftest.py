import pytest
from selenium import webdriver


# def pytest_addoption(parser):
#     parser.addoption(
#         "--browser_name", action="store", default="chrome"
#     )
# # To run in specific browser you need to run command like py.test --browser_name firefox
#
# # Practice Test 1
# @pytest.fixture(scope="class")
# def invokebrowser(request):
#
#     browser_name = request.config.getoption("browser_name") # This will get the value  of browser name
#     if browser_name == "chrome":
#         driver = webdriver.Chrome()
#     elif browser_name == "firefox":  #elif means else if
#         driver = webdriver.Firefox()
#     elif browser_name == "IE":  # elif means else if
#         print("IE driver code")
#     driver.get("https://rahulshettyacademy.com/angularpractice/")
#     driver.maximize_window()
#
#     request.cls.driver = driver
#     yield
#     driver.quit()
#
# # Practice Test 2
# @pytest.fixture(scope="class")
# def lunchbrowser(request):
#
#     driver = webdriver.Chrome()
#     driver.get("https://demo.automationtesting.in/Index.html")
#     driver.maximize_window()
#
#     request.cls.driver = driver
#     yield
#     driver.quit()
#
# # Practice Test 3
# @pytest.fixture(scope="class")
# def PracticeTest1(request):
#
#     driver = webdriver.Chrome()
#     driver.get("https://demo.automationtesting.in/Index.html")
#     driver.maximize_window()
#
#     request.cls.driver = driver
#     yield
#     driver.quit()
#
# @pytest.fixture(scope="class")
# def openbrowser(request):
#     driver = webdriver.Chrome()
#     driver.get("https://automationteststore.com/")
#     driver.maximize_window()
#     request.cls.driver = driver
#     yield
#     driver.quit()
#

import pytest
from selenium import webdriver
import os
import time
import requests

# ----------------------
# Browser option CLI
# ----------------------
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome"
    )
# Usage: py.test --browser_name firefox


# ----------------------
# Helper: Wait for Selenium (Docker)
# ----------------------
def wait_for_selenium(host="selenium", port=4444, timeout=30):
    """Wait until Selenium Grid is ready before running tests"""
    url = f"http://{host}:{port}/wd/hub/status"
    start = time.time()
    while True:
        try:
            r = requests.get(url)
            if r.status_code == 200:
                return
        except:
            pass
        if time.time() - start > timeout:
            raise Exception("Selenium not ready after 30s")
        time.sleep(1)


# ----------------------
# Fixture: Docker/Remote Selenium
# ----------------------
@pytest.fixture(scope="class")
def docker_browser(request):
    selenium_host = os.getenv("SELENIUM_HOST", "selenium")
    wait_for_selenium(selenium_host)

    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Remote(
        command_executor=f"http://{selenium_host}:4444/wd/hub",
        options=options
    )
    request.cls.driver = driver
    yield driver
    driver.quit()


# ----------------------
# Practice Test Fixtures (Local)
# ----------------------

# Practice Test 1
@pytest.fixture(scope="class")
def invokebrowser(request):
    browser_name = request.config.getoption("browser_name")
    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    elif browser_name == "IE":
        print("IE driver code")
    driver.get("https://rahulshettyacademy.com/angularpractice/")
    driver.maximize_window()
    request.cls.driver = driver
    yield
    driver.quit()


# Practice Test 2
@pytest.fixture(scope="class")
def lunchbrowser(request):
    driver = webdriver.Chrome()
    driver.get("https://demo.automationtesting.in/Index.html")
    driver.maximize_window()
    request.cls.driver = driver
    yield
    driver.quit()


# Practice Test 3
@pytest.fixture(scope="class")
def PracticeTest1(request):
    driver = webdriver.Chrome()
    driver.get("https://demo.automationtesting.in/Index.html")
    driver.maximize_window()
    request.cls.driver = driver
    yield
    driver.quit()


# Example site fixture
@pytest.fixture(scope="class")
def openbrowser(request):
    driver = webdriver.Chrome()
    driver.get("https://automationteststore.com/")
    driver.maximize_window()
    request.cls.driver = driver
    yield
    driver.quit()