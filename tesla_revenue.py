from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)


driver.get("https://en.wikipedia.org/wiki/Tesla,_Inc.")

time.sleep(5)

revenue_element = driver.find_element("xpath", "//table[contains(@class, 'infobox')]//th[contains(text(),'Revenue')]/following-sibling::td")

print("Tesla Revenue:", revenue_element.text)

driver.quit()
