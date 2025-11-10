
from selenium.webdriver.common.by import By

def get_profile_experience(driver):
    # job_role_xp = ("//div[contains(@class,'DSUctptMxNRJkUPXUsjyvtIrWWbvQFNQrtexHQbP')]"
    #       "//div[contains(@class,'display-flex') and contains(@class,'flex-column')]"
    #       "//div[contains(@class,'display-flex') and contains(@class,'flex-row')]"
    #       "//a[@data-field='experience_company_logo']"
    #       "//div[contains(@class,'display-flex') and  contains(@class,'flex-wrap')"
    #       "//div[contains(@class,'display-flex')"
    #       "//div[contains(@class,'display-flex')"
    #       "//div[contains(@class,'display-flex')"
    #       "//span[@aria-hidden='true']")
    
    
    job_role_xp = ("//div[@data-view-name='profile-component-entity']"
                "//a[@data-field='experience_company_logo' and contains(@class,'flex-column')]"
                "//div[contains(@class,'t-bold')]//span[@aria-hidden='true']")
    

    company_xp = ("//div[contains(@class,'DSUctptMxNRJkUPXUsjyvtIrWWbvQFNQrtexHQbP')]"
        "//div[contains(@class,'display-flex') and contains(@class,'flex-column')]"
        "//div[contains(@class,'display-flex') and contains(@class,'flex-row')]"
        "//a[@data-field='experience_company_logo']"
        "//span[contains(@class,'t-14') and contains(@class,'t-normal')]"
        "//span[@aria-hidden='true']")
    
    
    role_divs = driver.find_elements(By.XPATH,job_role_xp)
    company_divs = driver.find_elements(By.XPATH,company_xp)

    data = []
    for role,company in zip(role_divs,company_divs):
        role = role.text.strip()
        company = company.text.strip()
        data.append((company,role))
        
    return data
        