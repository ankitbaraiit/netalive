# -*- coding: utf-8 -*-
"""
ANB Keepalive - Auto-login script for captive portal
Keeps session alive and re-logins after timeout
"""

import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import sys

# ---------------- Timer Utility ---------------- #
def display_timer(seconds):
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    print(f" Remaining: {hours}h {minutes}m {secs}s ", end="\r", flush=True)

# ---------------- Login Function ---------------- #
def login(driver, username, password):
    try:
        username_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, 'ft_un'))
        )
        password_field = driver.find_element(By.ID, 'ft_pd')
        login_button = driver.find_element(By.CSS_SELECTOR, 'input[type="submit"]')

        username_field.clear()
        password_field.clear()
        username_field.send_keys(username)
        password_field.send_keys(password)
        login_button.click()
        print("Login successful")
    except Exception as e:
        print(f"Login failed: {e}")

# ---------------- Logout Function ---------------- #
def logout(driver):
    try:
        logout_link = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, 'logout'))
        )
        logout_link.click()
        print(" Logout successful")
        return True
    except Exception:
        print(" No logout link found")
        return False

# ---------------- Main Program ---------------- #
def main():
    start_time = time.time()
    total_seconds = 5 * 60 * 60   # 5 hours

    url = os.environ.get("PORTAL_URL", "http://192.168.249.1:1000/login?")
    username = os.environ.get("PORTAL_USERNAME")
    password = os.environ.get("PORTAL_PASSWORD")

    if not username or not password:
        print("Error: Set PORTAL_USERNAME and PORTAL_PASSWORD environment variables.")
        print("Example:")
        print("  export PORTAL_USERNAME='your_username'")
        print("  export PORTAL_PASSWORD='your_password'")
        sys.exit(1)

    # Setup Chrome
    options = webdriver.ChromeOptions()
    options.add_argument('--ignore-ssl-errors=yes')
    options.add_argument('--ignore-certificate-errors')
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    # options.add_argument('--headless')  # run in background without opening browser

    driver = webdriver.Chrome(options=options)
    driver.get(url)

    first_run = True
    while True:
        try:
            elapsed_time = int(time.time() - start_time)

            if first_run or elapsed_time >= total_seconds:
                # Try logout first
                logout(driver)
                time.sleep(3)

                # Refresh and login
                driver.refresh()
                login(driver, username, password)

                start_time = time.time()
                first_run = False

            # Countdown
            remaining_time = int(total_seconds - (time.time() - start_time))
            if remaining_time < 0:
                remaining_time = 0
            display_timer(remaining_time)

            time.sleep(1)

        except KeyboardInterrupt:
            print("\nScript stopped by user.")
            driver.quit()
            sys.exit(0)

        except Exception as e:
            print(f"Error: {e}, retrying...")
            driver.refresh()
            time.sleep(10)

if __name__ == "__main__":
    main()
