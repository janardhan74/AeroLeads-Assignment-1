from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pickle

from profile_about import *
from profile_desc import *
from profile_education import *
from profile_name import *
from profile_experience import *

def get_profile_details(profile_url,driver):
    driver.get(profile_url)
    WebDriverWait(driver, 20).until(
        lambda d: d.execute_script('return document.readyState') == 'complete'
    )
    time.sleep(2)
    
    name = get_profile_name(driver)
    desc = profile_description(driver)
    
    about = get_profile_about(driver)
    
    exp = get_profile_experience(driver)
    
    edu = get_profile_education(driver)


    print(name)
    print(desc)
    print(about)
    print(exp)
    print(edu)
    
    data = {"name":name,
            "desc":desc,
            "about":about,
            "experience":exp,
            "education":edu}
    
    return data
    
        
    
    
    