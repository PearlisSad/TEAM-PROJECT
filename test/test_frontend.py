from app import *
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep

browser = webdriver.Chrome(ChromeDriverManager().install())

class TestStringMethods(unittest.TestCase):
    
    def test_login(self):
        browser.get('http://127.0.0.1:5000/login')
        sleep(1)
        browser.find_element(By.ID, "id_username").send_keys("Tommy")
        browser.find_element(By.ID, "id_password").send_keys("password")
        browser.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        assert browser.title != "401 Unauthorized"
        browser.get('http://127.0.0.1:5000/logout')
        sleep(1)
        browser.get('http://127.0.0.1:5000/status-waiter')
        sleep(1)
        assert browser.title == "401 Unauthorized"
        
    def test_buttons(self):
        browser.get('http://127.0.0.1:5000/')

if __name__ == '__main__':
    unittest.main()