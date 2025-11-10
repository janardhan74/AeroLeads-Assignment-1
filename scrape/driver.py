from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pickle
import pandas as pd

from profile import get_profile_details
from creds import * 
from data import *


options = Options()
# options.add_argument("--headless")  # run without GUI
options.add_argument("--disable-gpu")  # recommended for Windows
# options.add_argument("--window-size=1920,1080")
# options.add_argument("--log-level=3")  # suppress console logs

service = Service(r"C:\Users\janar\OneDrive\Documents\jobs\AeroLeads\Scrape Linkedin\msedgedriver.exe")

driver = webdriver.Edge(service=service, options=options)
wait = WebDriverWait(driver, 20)


# --- Open LinkedIn ---
driver.get("https://www.linkedin.com/login?fromSignIn=true&trk=guest_homepage-basic_nav-header-signin")
time.sleep(2)



email_input = driver.find_element(By.XPATH, "/html/body/div[1]/main/div[2]/div[1]/form/div[1]/input")
email_input.send_keys(email)

password_input = driver.find_element(By.XPATH, "/html/body/div[1]/main/div[2]/div[1]/form/div[2]/input")
password_input.send_keys(password)


login_button_xp = ("//div[contains(@class,'login__form_action_container')]"
                   "//button[@aria-label='Sign in']")
login_button = driver.find_element(By.XPATH, login_button_xp)
login_button.click()

print("✅ Logged in successfully (headless mode)")
time.sleep(2)


# Save cookies
pickle.dump(driver.get_cookies(), open("linkedin_cookies.pkl", "wb"))
print("Cookies saved!")

details = []

for profile in profiles:
    print(f"At {profile}")
    data = get_profile_details(profile, driver)
    details.append(data)


print("-"*50)
print(details)



# for profile in details:
#     profile['experience'] = '; '.join([f"{a} - {b}" for a, b in profile.get('experience', [])]) if profile.get('experience') else ''
#     profile['education'] = '; '.join([f"{a} - {b}" for a, b in profile.get('education', [])]) if profile.get('education') else ''
    
def to_text_list(value):
    """Convert list/tuple/dict forms of experience/education to a single '; ' string."""
    if not value:
        return ""
    if isinstance(value, str):
        return value
    parts = []
    if isinstance(value, (list, tuple)):
        for item in value:
            if isinstance(item, (list, tuple)) and len(item) >= 2:
                parts.append(f"{item[0]} - {item[1]}")
            elif isinstance(item, dict):
                a = (item.get('org') or item.get('company') or item.get('employer') or
                     item.get('institution') or item.get('school') or item.get('name') or "")
                b = (item.get('role') or item.get('title') or item.get('position') or
                     item.get('degree') or item.get('program') or item.get('desc') or "")
                parts.append(f"{a} - {b}".strip(" -"))
            else:
                parts.append(str(item))
        return "; ".join([p for p in parts if p])
    return str(value)

# Ensure data is a list of dicts
if isinstance(data, dict):
    data = [data]
assert isinstance(data, list), "data must be a list (each item a dict/profile)."

# Build flat rows
rows = []
for prof in details:
    row = {k: v for k, v in prof.items() if k not in ("experience", "education")}
    row["experience"] = to_text_list(prof.get("experience"))
    row["education"]  = to_text_list(prof.get("education"))
    rows.append(row)

df = pd.DataFrame(rows)
df.to_csv("linkedin_profiles.csv", index=False, encoding="utf-8-sig")

driver.quit()
print("✅ Browser closed (still headless).")
