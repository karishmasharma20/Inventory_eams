import time

from selenium.webdriver.support.select import Select

from Pages.requisition_page import req_creation,By,Requisition,user_list,req_creationf
import random
number = []
for _ in range(1):
    random_num = random.randint(100, 999)
    number.append(random_num)
class quotation_create_recieve(req_creation):
    def link_quote_required(self):
        # self.driver.execute_script('window.open("https://inventory.macobiz.net/stock/QuotationForm.aspx");')
        # tabs2 = self.driver.window_handles
        # self.driver.switch_to.window(tabs2[1])
        self.navigate_to('stock/QuotationForm.aspx')
    def quote_creation(self):
        self.i_wait(10)
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtreqno').send_keys(str(Requisition[0]))
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(3)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_btnGetdetial').click()
        time.sleep(1)
        first_check = self.driver.find_element(By.XPATH,'//td[label[@for="ctl00_ContentPlaceHolder1_ListBox1_0"]]/input')
        time.sleep(1)
        first_check.click()
        time.sleep(1)
        vendor_name = self.driver.find_element(By.XPATH,'//td[label[@for="ctl00_ContentPlaceHolder1_ListBox1_0"]]/label').text
        self.ven.append(str(vendor_name))
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_GridView1_ctl02_chlSelect').click()
        time.sleep(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_save').click()
        time.sleep(10)
        alert = self.driver.switch_to.alert
        print(alert.text)
        alert.accept()
        time.sleep(1)
    def recieve_link(self):
        # self.driver.execute_script('window.open("https://inventory.macobiz.net/stock/Quotation_Recive.aspx");')
        # tabs2 = self.driver.window_handles
        # self.driver.switch_to.window(tabs2[1])
        self.navigate_to('stock/Quotation_Recive.aspx')
    def quotation_recieve(self):
        self.i_wait(10)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtreqno').send_keys(str(Requisition[0]))#str(Requisition[0]))
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtquot').send_keys('')
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_btn_detail').click()
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtQuotation').send_keys('SAS/'+str(number[0])+'/2025 ')
        time.sleep(1)
        self.driver.find_element(By.XPATH, '//table[@class="mGrid"]/tbody/tr[2]/td[8]/input').send_keys(180)
        time.sleep(1)
        gst = Select(self.driver.find_element(By.XPATH, '//table[@class="mGrid"]/tbody/tr[2]/td[9]/select'))
        time.sleep(1)
        gst.select_by_index(1)
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@value="Update"]').click()
        time.sleep(3)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            pass



quote = quotation_create_recieve()


# '2' * 1 = 2






