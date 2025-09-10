from selenium import webdriver
import pytest
from selenium.webdriver.chrome.service import Service

Service = Service(Executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=Service)
driver.get("https://google.com")

