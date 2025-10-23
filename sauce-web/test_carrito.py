from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from main import login


def test_carrito():
    driver = webdriver.Chrome() 
    driver.get("https://www.saucedemo.com/")

    login(driver)  # ✅ se espera hasta que cargue el inventario

    # Esperar que el botón aparezca y hacer clic
    add_to_cart_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    )
    add_to_cart_button.click()

    # Confirmar que se agregó al carrito
    cart_icon = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
    )
    cart_icon.click()

    # Verificar producto en el carrito
    item_name = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_item_name"))
    )
    assert "Sauce Labs Backpack" in item_name.text

    print("✅ Test completado: el producto fue agregado al carrito correctamente.")
    driver.quit()

test_carrito()

 

