from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class BasePage(object):

    def __init__(self, driver= webdriver.Chrome()):
        self.driver = driver
        self.base_url = "https://inventory.macobiz.net/"
        self.TIMEOUT = 10
        self.wait = WebDriverWait(self.driver, self.TIMEOUT)
        self.action = ActionChains(self.driver)
        self.Keys = Keys
        self.main_url = []
        self.po_num = []
        self.ven = []
    def navigate_to(self, url_extension: object) -> object:
        self.driver.get(self.base_url + url_extension)
    def i_wait(self,sec):
        self.driver.implicitly_wait(sec)
    def open_page(self,header,sub_header,page):
        self.driver.find_element(By.XPATH,header).click()
        self.i_wait(10)
        self.driver.find_element(By.XPATH,sub_header).click()
        self.i_wait(10)
        self.driver.find_element(By.XPATH,page).click()
        self.i_wait(10)