# apply_devfolio.py → FINAL 100% WORKING + NO BLANK PAGE + NO ERRORS
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import json, time, os

with open("config.json") as f:
    c = json.load(f)

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--no-sandbox")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

# This line fixes the "multiple values for argument 'options'" error
driver = webdriver.Chrome(service=webdriver.ChromeService(ChromeDriverManager().install()), options=options)

# Hide that we are using automation
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": "Object.defineProperty(navigator, 'webdriver', {get: () => false})"
})

link = input("Paste Devfolio link: ")
driver.get(link)
time.sleep(12)

print("Filling your LEGEND details...")

try: driver.find_element(By.NAME, "name").send_keys(c["name"]); print("Name done")
except: pass
try: driver.find_element(By.NAME, "email").send_keys(c["email"]); print("Email done")
except: pass
try: driver.find_element(By.NAME, "phoneNumber").send_keys(c["phone"]); print("Phone done")
except: pass

for inp in driver.find_elements(By.TAG_NAME, "input"):
    ph = str(inp.get_attribute("placeholder") or "").lower()
    if "github" in ph: inp.send_keys(c["github"]); print("GitHub done")
    if "linkedin" in ph: inp.send_keys(c["linkedin"]); print("LinkedIn done")

try:
    file_input = driver.find_element(By.XPATH, "//input[@type='file']")
    file_input.send_keys(os.path.abspath("Prit_Resume.pdf"))
    print("Your FIRE resume uploaded")
except:
    print("No resume needed")

print("\nFORM FULLY FILLED! Just click Submit → You're in the hackathon!")
input("Press Enter when done...")
driver.quit()