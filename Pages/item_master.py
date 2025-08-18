import time

from selenium.webdriver.support.select import Select

from Pages.Login_page import Login
from selenium.webdriver.common.by import By

item_code = []


class item_cre_master(Login):
    def item_link(self,item_name):
        self.driver.execute_script("window.open('https://inventory.macobiz.net/stock/rowmat.aspx', '_blank');")
        time.sleep(1)
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[1])
        item_id = self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtnameprt')
        item_code.append(item_id)
        category = Select(self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_drpmgp'))
        category.select_by_value('1')
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtname').send_keys(str(item_name))
        time.sleep(1)
        unit = Select(self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtunit'))
        unit.select_by_value('1')
        time.sleep(1)
        asset = Select(self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_drpItemtype'))
        asset.select_by_value('1')
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtspec').send_keys('test_2025')
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_btnitem').click()
    def item_list(self):
        self.driver.get('https://inventory.macobiz.net/index_inv.aspx/')
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//span[text()="General Master"]').click()
        time.sleep(1)
        self.driver.find_element(By.ID,'Item_List_3')
        time.sleep(1)
        url = self.driver.find_element(By.ID,'Item_List_3').get_attribute('title')
        time.sleep(1)

        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[1])
        self.driver.find_element(By.XPATH,'//input[@placeholder="Search Item_Code"]').send_keys(str(item_code[0]))
        time.sleep(1)
        self.driver.find_element(By.ID,'btnSearch').click()
        time.sleep(1)
        list_text =  self.driver.find_element(By.XPATH,'///span[text()="'+str(item_code[0])+'"]').text
        assert list_text == str(item_code[0]),f'item not saved'
        time.sleep(1)
    def update_item(self):
        ele =self.driver.find_element(By.XPATH,'(//div[@class="d-flex"]/div)[2]')
        time.sleep(1)
        self.action.move_to_element(ele).click().perform()
        time.sleep(1)
        self.driver.find_element(By.XPATH,'(//table[@id="Table1"]/tbody/tr/td[4]').send_keys('')
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//input[@name="ctl00$ContentPlaceHolder1$btnitem"]')
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//input[@name="ctl00$ContentPlaceHolder1$btncnl"]').click()
        time.sleep(1)









im = item_cre_master()


