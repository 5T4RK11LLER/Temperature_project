import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import os
from dotenv import load_dotenv

load_dotenv()
GIT_USER = os.getenv('GIT_USER')
GIT_PASS = os.getenv('GIT_PASS')
EMAIL = os.getenv('EMAIL')

def found_browser():
    driver = webdriver.Firefox()
    return driver

def conect_wokwi(driver):
    driver.get("https://wokwi.com/")

def found_button_log_in(driver):
    while True:
        try:
            elem = driver.find_element(By.CSS_SELECTOR, ".mui-190db18")
            if elem:
                print("elem found")
                break
            else:
                print("Element not found")
        except Exception as e:
            print(e)
    return elem

def initialize_session(elem):
    elem.click()

def click_element(driver, elemt, expected_locator=None):
    try:
        elemt.click()
        if expected_locator:
            WebDriverWait(driver, 15).until(EC.presence_of_element_located(expected_locator))
            print("Clic exitoso")
    except Exception as e:
        print(e)

def change_window(driver):
    main_window = driver.current_window_handle
    print("main_window found {}".format(main_window))
    all_windows = driver.window_handles
    for current_window in all_windows:
        if current_window != main_window:
            driver.switch_to.window(current_window)
            print("URL_Change_to: {} ".format(current_window))
            return main_window
    print("No se encontró otra ventana")

def return_to_main_window(driver, main_window):
    driver.switch_to.window(main_window)
    print("Regresó a la ventana principal: {}".format(driver.current_url))

def fill_google(driver,EMAIL):
    google_extension = "@gmail.com"
    change_window(driver)

    # Esperar a que la URL de Google cargue completamente
    WebDriverWait(driver, 15).until(EC.url_contains("accounts.google.com"))
    print("Página de Google cargada: {}".format(driver.current_url))

    # Esperar el campo de email
    email = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.ID, "identifierId")))
    email.send_keys(EMAIL + google_extension)
    print("Email ingresado correctamente")

    next_button = driver.find_element(By.XPATH, "//span[text()='Next']/..")
    click_element(driver, next_button, (By.XPATH, "//button[text()='Next']"))


def fill_github(driver,GIT_USER, GIT_PASS):
    main_window = change_window(driver)

    WebDriverWait(driver, 15).until(EC.url_contains("github.com/login"))
    print("Página de github cargada: {}".format(driver.current_url))

    login_field = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.ID, "login_field")))
    login_field.send_keys(GIT_USER)

    git_pass = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.ID, "password")))
    git_pass.send_keys(GIT_PASS)

    next_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.NAME, "commit")))
    next_button.click()

    # Esperar que la ventana de GitHub se cierre
    WebDriverWait(driver, 30).until(lambda d: len(d.window_handles) == 1)
    return_to_main_window(driver, main_window)

    # Esperar que el modal de login DESAPAREZCA (señal de login exitoso)
    WebDriverWait(driver, 60).until(
        EC.invisibility_of_element_located((By.CSS_SELECTOR, '[aria-labelledby="signup-modal-title"]'))
    )
    print("Login completado, modal cerrado")

    # Esperar que aparezca el avatar (confirma que el usuario está logueado)
    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".MuiAvatar-root img"))
    )
    print("Avatar encontrado, sesión activa: {}".format(driver.current_url))


def go_to_projects(driver):
    avatar_btn = driver.find_element(By.CSS_SELECTOR, ".MuiAvatar-root img[src*='googleusercontent']")
    click_element(driver, avatar_btn, (By.CSS_SELECTOR, ".MuiAvatar-root img[src*='googleusercontent']"))
    print("Avatar clickeado")

    projects_page = driver.find_element(By.CSS_SELECTOR, 'a[href="/dashboard/projects"]')
    click_element(driver, projects_page, (By.CSS_SELECTOR, 'a[href="/dashboard/projects"]'))

    WebDriverWait(driver, 60).until(EC.url_contains("/dashboard/projects"))
    print("En proyectos: {}".format(driver.current_url))

    # Esperar que el proyecto sea visible en el DOM
    projects_link = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'a[href="/projects/465216555942268929"]'))
    )

    # Scroll hasta el elemento y clic con JavaScript
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", projects_link)
    time.sleep(0.5)
    driver.execute_script("arguments[0].click();", projects_link)

    WebDriverWait(driver, 15).until(EC.url_contains("/projects/465216555942268929"))
    print("En proyecto: {}".format(driver.current_url))

def log_in_wokwi(driver):
    print("Desea iniciar con ?")
    print("1) Google")
    print("2) Github")
    print("3) Email")
    option_log_in = int(input())

    if option_log_in == 1:
        google_option = driver.find_element(By.XPATH, "//button[contains(text(), 'Continue with Google')]")
        click_element(driver, google_option, (By.XPATH, "//div[@id='google-login']"))
        fill_google(driver)

    elif option_log_in == 2:
        github_option = driver.find_element(By.XPATH, "//button[contains(text(), 'Continue with GitHub')]")
        click_element(driver, github_option, (By.XPATH, "//div[@id='github-login']"))
        fill_github(driver,GIT_USER, GIT_PASS)

    elif option_log_in == 3:
        email_option = driver.find_element(By.XPATH, "//button[contains(text(), 'Continue with Email')]")
        click_element(driver, email_option, (By.XPATH, "//input[@type='email']"))
    return option_log_in

def get_project_ready(driver):
    from selenium.webdriver.common.action_chains import ActionChains

    # Forzar foco en la ventana
    driver.maximize_window()
    driver.execute_script("window.focus();")

    WebDriverWait(driver, 60).until(
        EC.element_to_be_clickable(
            (By.XPATH, '//button[@aria-label="Start the simulation"]')
        )
    )
    time.sleep(30)

    ready_btn = WebDriverWait(driver, 60).until(
        EC.element_to_be_clickable(
            (By.XPATH, '//button[@aria-label="Start the simulation"]')
        )
    )

    # Forzar foco en el elemento antes del clic
    driver.execute_script("arguments[0].focus();", ready_btn)
    time.sleep(0.5)

    actions = ActionChains(driver)
    actions.move_to_element(ready_btn).click().perform()
    print("Clic realizado")

    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located(
            (By.XPATH, '//button[@aria-label="Restart the simulation"]')
        )
    )
    print("Simulación iniciada ✓")

# ← Esperar que el ESP32 imprima el primer input en el serial
    print("Esperando prompt del ESP32...")
    WebDriverWait(driver, 60).until(
        lambda d: "Introduzca" in d.find_element(By.CSS_SELECTOR, ".xterm-rows").text
    )
    print("ESP32 listo, enviando datos...")


def send_serial_input(driver, text):
    serial_input = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".xterm-helper-textarea"))
    )
    driver.execute_script("arguments[0].focus();", serial_input)
    serial_input.send_keys(text + "\n")
    time.sleep(1)
    print(f"Enviado: {text}")

def fill_hivemq_settings(driver):
    HIVEMQ_ID     = os.getenv('HIVEMQ_ID')
    HIVEMQ_BROKER = os.getenv('HIVEMQ_BROKER')
    HIVEMQ_PORT   = os.getenv('HIVEMQ_PORT')
    HIVEMQ_USER   = os.getenv('HIVEMQ_USER')
    HIVEMQ_PASS   = os.getenv('HIVEMQ_PASS')

    send_serial_input(driver, HIVEMQ_ID)
    send_serial_input(driver, HIVEMQ_BROKER)
    send_serial_input(driver, HIVEMQ_USER)
    send_serial_input(driver, HIVEMQ_PASS)
    send_serial_input(driver, HIVEMQ_PASS)
    time.sleep(120)

def main():
    driver = found_browser()
    conect_wokwi(driver)
    elem = found_button_log_in(driver)
    initialize_session(elem)
    log_in_wokwi(driver)
    go_to_projects(driver)
    get_project_ready(driver)
    fill_hivemq_settings(driver)

main()