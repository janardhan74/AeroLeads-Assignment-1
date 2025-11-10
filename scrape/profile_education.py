from selenium.webdriver.common.by import By


def get_profile_education(driver):
   
   section_xp = ("//section[@data-view-name='profile-card' and contains(@class,'pv-profile-card')]")
   school_xp = (
      ".//div[contains(@class,'RWpTAdk')]"  # list wrapper
      "//li//div[@data-view-name='profile-component-entity']"
      "//a[contains(@class,'flex-column')]"  # main education anchor
      "//div[contains(@class,'t-bold')]//span[@aria-hidden='true']"
   )

   degree_xp = (
      ".//div[contains(@class,'RWpTAdk')]"
      "//li//div[@data-view-name='profile-component-entity']"
      "//a[contains(@class,'flex-column')]"
      "//span[contains(@class,'t-14') and contains(@class,'t-normal') "
      "and not(contains(@class,'t-black--light'))]/span[@aria-hidden='true']"
   )
   
   year_xp = (
      ".//div[contains(@class,'RWpTAdk')]"
      "//li//div[@data-view-name='profile-component-entity']"
      "//a[contains(@class,'flex-column')]"
      "//span[contains(@class,'t-14') and contains(@class,'t-normal') "
      "and contains(@class,'t-black--light')]/span[@aria-hidden='true']"
   )
   
   # modify the 

      
   all_sections = driver.find_elements(By.XPATH,section_xp)
   
   for i,section in enumerate(all_sections):
      if not section.find_elements(By.XPATH, ".//div[@id='education' and contains(@class,'pv-profile-card__anchor')]"):
         continue
      
      
      school_divs = section.find_elements(By.XPATH,school_xp)
      degree_divs = section.find_elements(By.XPATH,degree_xp)
      data = []
      for school,degree in zip(school_divs,degree_divs):
          school = school.text.strip()
          degree = degree.text.strip()
          
          
          data.append((school,degree))
          
      return data

      