from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

def test_login_success():
    driver = webdriver.Chrome()
    driver.get("file:///home/runner/work/mini-devops-selenium/app/index.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("1234")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(1)

    message = driver.find_element(By.ID, "message").text
    assert message == "Login success!"

    driver.quit()
