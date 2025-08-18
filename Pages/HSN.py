import time
from selenium.webdriver.common.by import By
from Pages.Login_page import Login
hs = [{'code':'8546','rate':'18'}]

class HSN_mas(Login):
    def Hsn_creation(self,code,rate):
        self.driver.get('https://inventory.macobiz.net/index_inv.aspx/')
        self.driver.find_element(By.XPATH,'//span[text()="General Master"]').click()
        time.sleep(1)
        self.driver.find_element(By.ID,'HSN_Master_1')
        time.sleep(1)
        self.driver .find_element(By.ID,'HSN_Master_1').get_attribute('title')
        time.sleep(1)
        self.driver.find_element(By.ID,'txt_Code').send_keys(code)
        time.sleep(1)
        self.driver.find_element(By.ID,'txt_Rate').send_keys(rate)
        time.sleep(1)

        self.driver.find_element(By.ID,'btn_save1').click()
        time.sleep(1)
        # self.driver.find_element(By.ID,'btn_reset1').click()
        time.sleep(1)
    def update_hsn(self,code,rate):
        frame = 'iframe_list'
        self.driver.switch_to.frame(frame)
        ele = self.driver.find_element(By.ID, '(//div[@class="d-flex"]/div)[2]')
        time.sleep(1)
        self.action.move_to_element(ele).click().perform()
        time.sleep(1)
        self.driver.execute_script('window.open("about:blank")')
        time.sleep(1)


