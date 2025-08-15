from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd

options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--disable-extensions")
options.add_argument("--start-maximized")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

driver.get("https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue")

WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.XPATH, '//table[contains(@class, "historical_data_table")]'))
)

tables = driver.find_elements(By.XPATH, '//table[contains(@class, "historical_data_table")]')
data = []

for row in tables[1].find_elements(By.TAG_NAME, "tr")[1:]:  # Skipping header row
    cols = row.find_elements(By.TAG_NAME, "td")
    if len(cols) == 2:
        date = cols[0].text.strip()
        revenue = cols[1].text.strip()
        data.append([date, revenue])

# Close browser
driver.quit()

# Convert to DataFrame
gme_revenue = pd.DataFrame(data, columns=["Date", "Revenue"])

# Display last 5 rows
print(gme_revenue.tail())
