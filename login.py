from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import pyautogui

driver = webdriver.Chrome() # NAVEGADOR QUE VOCE ESTIVER INSTALADO (FIREFOX, CHROME, ETC...)!!
driver.get('https://instagram.com') # URL DO SITE QUE DESEJA ENTRAR!!
driver.maximize_window() # DEIXA O WINDOWS EM TELA CHEIA!!
time.sleep(2) # APÓS 2 SEGUNDOS DE PÁGINA ABERTA ELE COMEÇA A COLOCAR AS INFOS QUE VOCE FORNECEU!!

# CLICA NO CAMPO EMAIL E COLOCA SEU USER/EMAIL!!
username = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[3]/div/div/div/div/div/div/div/div/div[2]/form/div/div[1]/div/div[1]/div/div/div[1]/input")
username.send_keys('SEU_@_AQUI')

# CLICA NO CAMPO SENHA E COLOCA SUA SENHA!!
password = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[3]/div/div/div/div/div/div/div/div/div[2]/form/div/div[1]/div/div[2]/div/div/div[1]/input")
password.send_keys('SUA_SENHA_AQUI')

# CLICA NO BOTÃO PARA ENTRAR!!
entrar = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[3]/div/div/div/div/div/div/div/div/div[2]/form/div/div[1]/div/div[3]/div/div/div/div[1]")
entrar.click()



time.sleep(3600) # TEMPO MAXIMO DE NAVEGADOR ABERTO!!

