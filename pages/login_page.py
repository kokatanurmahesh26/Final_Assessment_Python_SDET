from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time



class LoginPage:
    
    username=(By.ID, "username")
    password=(By.NAME,"password")
    submit_btn=(By.CLASS_NAME, "btn")
def __init__(self, driver):
        self.driver = driver
        
    def login(self,driver,user,pwd):
        wait = WebDriverWait(driver, 10)
        # wait.until(EC.presence_of_element_located((username))).send_keys("student")
        driver.find_element(*self.username).send_keys(user)
        driver.find_element(*self.password).send_keys(pwd)
        time.sleep(3) #used wait to see the execution
        driver.find_element(*self.submit_btn).click()