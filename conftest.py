import pytest
from selenium import webdriver
from config.env import ConfigReader
@pytest.fixture
def setup_and_teardown():
    #  Read config
    config = ConfigReader.read_config()
    env = config["qa"]   # since your YAML has only qa
    base_url = env["base_url"]
    #  Setup (Before test)
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(base_url)
    yield driver   #  test runs here
    #  Teardown (After test)
    driver.quit()