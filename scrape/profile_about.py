from selenium.webdriver.common.by import By



def get_profile_about(driver):
    # xp = ("//div[@dir='ltr' and contains(@class,'full-width') and "
    #       "contains(@class,'t-14') and contains(@class,'t-normal') and "
    #       "contains(@class,'t-black') and contains(@class,'display-flex') and "
    #       "contains(@class,'align-items-center')]"
    #       "//div[contains(@class,'full-width')]")
    
    xp = ("//div[contains(@class,'display-flex') and contains(@class,'ph5') and contains(@class,'pv3')]"
          "//div[contains(@class,'display-flex') and contains(@class,'full-width')]"
          "//div[contains(@class,'TpepbublXxMNnyvkGUgTMMdEacYnkUCoYFarXs')]"
          "//div[contains(@class,'tVbmzfsDLXOiESTRjvZdiBqDVnbMSMvApKg')]"
          "//span[@aria-hidden='true']")

    divs = driver.find_elements(By.XPATH, xp)
    
    
    if divs:
        first_div = divs[0]  # index 0 → first element
        text = first_div.text.strip()
        about = text
    
    else:
        about = "NA"

    # for i, div in enumerate(divs, start=1):
    #     # print(f"\n------ Element {i} ------")

    #     # # Print visible text
    #     # text = div.text.strip()
    #     # print("📝 Text content:")
    #     # print(text if text else "<no visible text>")

    #     # # Print inner HTML
    #     # inner_html = div.get_attribute("innerHTML")
    #     # print("\n📄 Inner HTML:")
    #     # print(inner_html[:800] + "..." if len(inner_html) > 800 else inner_html)  
    #     text = div.text.strip()
    #     print(text)
    
    return about
    
        
        
