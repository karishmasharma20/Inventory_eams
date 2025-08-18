import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
class Login:

    driver = webdriver.Chrome()
    def login(self,uid,passw,url):
        self.driver.get('https://eams.macobiz.net/login/userlogin.aspx')
        self.driver.maximize_window()
        self.driver.find_element(By.ID,'txtuser').send_keys(uid)
        self.driver.find_element(By.NAME,'txtpassword').send_keys(passw)
        self.driver.find_element(By.NAME,'btnlog').click()
        time.sleep(1)
        curremt_url = self.driver.current_url
        assert curremt_url == url,f'excpected url not match'

log = Login()

def test_login_1():
    log.login('sas@1','sas@1','https://eams.macobiz.net/selComp.aspx')
def test_login_2():
    log.login('','sas@1','https://eams.macobiz.net/login/userlogin.aspx')











