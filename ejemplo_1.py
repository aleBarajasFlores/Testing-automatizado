from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:49671/index.html")

usuario = driver.find_element(By.ID, "usuario")
password = driver.find_element(By.ID, "password")
botonIngresar = driver.find_element(By.CSS_SELECTOR,"button[type='submit']")

usuario.send_keys("ale")
password.send_keys("123")
botonIngresar.click()

print("Elementos localizados")

print("Pagina: ", driver.title)

time.sleep(2)

driver.quit()