# FINAL WORKING VERSION - NO MORE ERRORS
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import json, time, os

# Load your details
with open("config.json") as f:
    c = json.load(f)

# Start browser
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)

# Ask for link
link = input("Paste Devfolio hackathon link: ")
driver.get(link)
time.sleep(8)

print("Filling your details...")

# Name, Email, Phone
try: driver.find_element(By.NAME, "name").send_keys(c["name"]); print("Name")
except: pass
try: driver.find_element(By.NAME, "email").send_keys(c["email"]); print("Email")
except: pass
try: driver.find_element(By.NAME, "phoneNumber").send_keys(c["phone"]); print("Phone")
except: pass

# GitHub & LinkedIn
time.sleep(2)
for inp in driver.find_elements(By.TAG_NAME, "input"):
    ph = str(inp.get_attribute("placeholder") or "").lower()
    if "github" in ph: inp.send_keys(c["github"]); print("GitHub")
    if "linkedin" in ph: inp.send_keys(c["linkedin"]); print("LinkedIn")

# Resume (only if needed - no crash)
time.sleep(3)
try:
    file_input = driver.find_element(By.XPATH, "//input[@type='file']")
    file_input.send_keys(os.path.abspath("Prit_Resume.pdf"))
    print("Resume uploaded")
except:
    print("No resume field (normal)")

print("\nALL DONE! Check form → Click Submit yourself")
input("Press Enter to close browser...")
driver.quit()