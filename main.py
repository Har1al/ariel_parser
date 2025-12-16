import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from datetime import datetime
import time


def wait(target_time):
    while datetime.now() < target_time:
        time.sleep(0.001)


def main():
    driver = uc.Chrome()
    print('[+] Подключаем драйвер')

    driver.get(url='https://f-ariel.ru/')
    print('[+] Переходим на https://f-ariel.ru/')

    now = datetime.now()
    target_time = now.replace(hour=11, minute=00, second=0, microsecond=0)

    if now >= target_time:
        target_time = target_time.replace(day=target_time.day + 1)

    print(f"[+] Ожидаем время обновления {target_time.strftime('%H:%M:%S')}...")

    wait(target_time)

    print('[+] Обновляем страницу')
    driver.refresh()

    try:
        add = driver.find_element(By.XPATH, "//button[.//span[text()='Добавить в заявку']]")
        add.click()

        submit = driver.find_element(By.XPATH, "//button[.//span[text()='Оформить заявку']]")
        submit.click()
    except Exception as ex:
        print('[!] Не удалось нажать на кнопки!')
        print('Ошибка:\n')
        print(ex)

    print("[+] Скрипт завершил работу, но браузер остаётся открыт. "
          "Можете работать вручную. Для выхода нажмите CTRL+C.")

    while True:
        time.sleep(1)

if __name__ == '__main__':
    main()

