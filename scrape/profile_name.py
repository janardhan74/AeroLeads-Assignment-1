from selenium.webdriver.common.by import By


def get_profile_name(driver):
    
    elements = driver.find_elements(By.CLASS_NAME, "KBHHgtRjROTnwRjOMwzTcVgxuMtdAeDGTU")
    name = elements[0].text.strip()
    
    return name
