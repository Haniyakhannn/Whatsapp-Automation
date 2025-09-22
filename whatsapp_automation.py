import csv
import time
import pyperclip
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

chrome_options = Options()
chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
baseurl = "https://web.whatsapp.com"

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
driver.get(baseurl)
time.sleep(20)

print("Scan the QR code in WhatsApp, then press Enter here...")
input()


message = """ ANY  MESSAGE HERE """


with open("contacts.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # skip header

    for row in reader:
        if not row:  # skip empty rows
            continue
        phone = row[0].strip()  # sirf number CSV se lena
        sametab = f"{baseurl}/send?phone={phone}"
        driver.get(sametab)
        time.sleep(15)

        # Copy message (with all formatting & emojis) to clipboard
        pyperclip.copy(message)

        # Paste into WhatsApp input box
        content = driver.switch_to.active_element
        content.send_keys(Keys.CONTROL, "v")
        time.sleep(5)

        # Send the message
        content.send_keys(Keys.RETURN)
        time.sleep(8)

print("✅ All messages sent successfully!")