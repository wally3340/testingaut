from selenium import webdriver
import pytest

import time


def test_titulo():
    
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com")
        print(f"Titulo: {driver.title}")
        assert driver.title == "Swag Labs"
        time.sleep(4) 
    finally:
        driver.quit()
         
    
    