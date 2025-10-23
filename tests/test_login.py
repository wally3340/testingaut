
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pytest

def test_login_validation(login_in_driver):
    driver = webdriver.Chrome()
    
    try:
        driver = login_in_driver
        
        
        assert "/inventory.html" in driver.current_url, "No se redirigio correctamente al inventario"
        
    except Exception as e:
        print(f"Error en test login: {e}")
        raise
    finally:
        driver.quit()