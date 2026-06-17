from selenium import webdriver 
from selenium.webdriver.common.by import By #para como localizar os elementos por id ou classe
from selenium.webdriver.chrome.service import Service #gerenciamento do processo para organizaçao
from selenium.webdriver.chrome.options import Options #configurar comportamento do navegador antes de abrir
from selenium.webdriver.support.ui import WebDriverWait #aguardar ate certa condiçao ocorrer
from selenium.webdriver.support import expected_conditions as EC #espere até uma condição acontecer
from webdriver_manager.chrome import ChromeDriverManager #baixa e gerencia a versão correta do webdriver


def esperar_elemento(driver, by, seletor, tempo=100):
    return WebDriverWait(driver, tempo).until(
        EC.presence_of_element_located((by, seletor))
    )


options = Options()
# descomente a linha abaixo para caso queira rodar sem abrir o navegador(headless)
#options.add_argument("--headless")

driver = webdriver.Chrome( # declanrando para instancear o navegador e tornar o código mais legível
    service=Service(ChromeDriverManager().install()),
    options=options
)

try:
    driver.maximize_window() #navegador ja abre em janela grande

    #1. abrir site
    driver.get("https://www.saucedemo.com/")

    #2. login
    esperar_elemento(driver, By.ID, "user-name").send_keys("standard_user") #send_keys é usada para digitar um texto em um campo de entrada
    esperar_elemento(driver, By.ID, "password").send_keys("secret_sauce")
    esperar_elemento(driver, By.ID, "login-button").click() #click() simular click do mouse em um elemento da página

    #3. add produto ao carrinho
    esperar_elemento(driver, By.ID, "add-to-cart-sauce-labs-backpack").click()
    esperar_elemento(driver, By.ID, "add-to-cart-sauce-labs-bike-light").click()

    #4. ir para o carrinho 
    esperar_elemento(driver, By.CLASS_NAME, "shopping_cart_link").click()

    #5. clicar no checkout
    esperar_elemento(driver, By.ID, "checkout").click()

    #6. preencher dados
    esperar_elemento(driver, By.ID, "first-name").send_keys("Joao")
    esperar_elemento(driver, By.ID, "last-name").send_keys("Santiago")
    esperar_elemento(driver, By.ID, "postal-code").send_keys("20000000")

    #7. avançar
    esperar_elemento(driver, By.ID, "continue").click()

    #8. finalizar pedido
    esperar_elemento(driver, By.ID, "finish").click()

    #9. capturar mensagem final
    mensagem = esperar_elemento(driver, By.CLASS_NAME, "complete-header").text #copia o texto podendo ser armazenado ou exibido
    print("Mensagem final:", mensagem)

    #10. salvar print da tela final
    driver.save_screenshot("Thank_you_for_your_order.png")#método para printar tela atual e salvar como arquivo de imagem

except Exception as erro:
    print("Ocorreu um erro:", erro)

finally:
    driver.quit()
