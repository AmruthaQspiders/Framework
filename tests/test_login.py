'''from pages.login_page import LoginPage
from utils.loggers import get_logger

def test_valid_login(setup):
    driver = setup
    lp = LoginPage(driver)

    lp.click_login()
    get_logger().info("Starting valid login test")
    lp.enter_email("megharavi123@gmail.com")
    lp.enter_password("mEGHA@123")
    lp.click_login_button()
assert "https://demowebshop.tricentis.com/" == driver.current_url,"Login failed."'''


import pytest
from config.env import ConfigReader
from pages.login_page import LoginPage
from utils.loggers import get_logger

loggers = get_logger()
@pytest.mark.smoketest
def test_valid_login(setup_and_teardown):
    lp = LoginPage(setup_and_teardown)
    config = ConfigReader.read_config()
    env = config["qa"]

    BASE_URL = env["base_url"]
    USERNAME = env["username"]
    PASSWORD = env["password"]

    loggers.info("Starting valid login test")
    lp.click_login()
    lp.enter_email(USERNAME)
    lp.enter_password(PASSWORD)
    lp.click_login_button()

