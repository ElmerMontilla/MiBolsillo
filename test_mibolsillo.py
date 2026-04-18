from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

print("--- INICIANDO PRUEBA AUTOMATIZADA DE MIBOLSILLO ---")

driver = webdriver.Chrome()

try:
    ruta_archivo = "file://" + os.path.abspath("index.html")
    driver.get(ruta_archivo)
    time.sleep(2)

    input_desc = driver.find_element(By.ID, "descripcion")
    input_monto = driver.find_element(By.ID, "monto")
    select_tipo = driver.find_element(By.ID, "tipo")
    btn_guardar = driver.find_element(By.ID, "btn-guardar")

    print("Ejecutando: Registrando Ingreso de $1000...")
    input_desc.send_keys("Sueldo Quincena")
    input_monto.send_keys("1000")
    select_tipo.send_keys("ingreso")
    btn_guardar.click()
    time.sleep(1.5)

    print("Ejecutando: Registrando Gasto de $200...")
    input_desc.send_keys("Supermercado")
    input_monto.send_keys("200")
    select_tipo.send_keys("gasto")
    btn_guardar.click()
    time.sleep(1.5)

    print("Verificando el cálculo del balance...")
    balance_pantalla = driver.find_element(By.ID, "balance-total").text
    
    assert "$800.00" in balance_pantalla
    
    print("RESULTADO (PASS): La prueba fue EXITOSA. El balance es exactamente $800.00")

except AssertionError:
    print(f"RESULTADO (FAIL): Error matemático. Se esperaba $800.00 pero se obtuvo {balance_pantalla}")
except Exception as e:
    print(f"ERROR CRÍTICO DEL SISTEMA: {e}")

finally:
    print("Cerrando navegador en 3 segundos...")
    time.sleep(3)
    driver.quit()