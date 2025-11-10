from selenium.webdriver.common.by import By


def profile_description(driver):
    elements = driver.find_elements(
        By.XPATH,
        "//div[contains(@class, 'text-body-medium') and contains(@data-generated-suggestion-target, 'urn:li:fsu_profileActionDelegate:')]"
    )
    
    # for elem in elements:
    desc = elements[0].text.strip()
    
    return desc
    
    