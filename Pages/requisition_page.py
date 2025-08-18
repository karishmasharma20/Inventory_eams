import time
from selenium.webdriver.support.select import Select
from Pages.Login_page import Login,By,user_list
# import Inventory_login

Requisition = []
net_am = []
loc_cos = []
it_acc = []
class req_creation(Login):
    def link(self):
        self.driver.execute_script('window.open("https://inventory.macobiz.net/stock/requisitionVendor.aspx");')
        tabs2 = self.driver.window_handles
        self.driver.switch_to.window(tabs2[1])
        time.sleep(4)

    def create_request(self):
        req_no = self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_req_no').get_attribute('value')
        Requisition.append(str(req_no))
        self.driver.find_element(By.ID, "ctl00_ContentPlaceHolder1_txtlocation").send_keys('delhi')
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        nature_of_purchase = Select(self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_ddltxtnature'))
        nature_of_purchase.select_by_index(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_txtdeptcost').send_keys('TEST')
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        self.driver.find_element(By.XPATH, '//span[text()="Add Item"]').click()
        ele = 'frmItem'
        time.sleep(1)
        self.driver.switch_to.frame(ele)
        self.driver.implicitly_wait(50)
        self.driver.find_element(By.XPATH, '//input[@placeholder="Item Name/Item Code"]').send_keys('rfid_test')
        time.sleep(1)
        self.driver.find_element(By.ID, 'btnSearch').click()
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.XPATH, '//tr[td[text()="SAS/121/2024"]]/td[1]/input[1]').click()
        time.sleep(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_btn_save').click()
        time.sleep(2)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
            time.sleep(1)
        except:
            pass
        time.sleep(2)
        try:
            alert_2 = self.driver.switch_to.alert
            alert_2.accept()
            time.sleep(1)
        except:
            pass
        self.driver.switch_to.default_content()
        time.sleep(1)
        self.driver.execute_script("$('#btngetdetails').click()")
        time.sleep(1)
        dropdown = Select(self.driver.find_element(By.XPATH, '//table[@class="myGrid"]/tbody/tr[2]/td[11]/select'))
        dropdown.select_by_index(1)
        time.sleep(1)
        # rm.check_cal()
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_save').click()
        time.sleep(1.5)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
            time.sleep(1)
        except:
            pass
        time.sleep(2)
        try:

            alert_2 = self.driver.switch_to.alert
            alert_2.accept()
            time.sleep(1)
        except:
            pass
    def both_url(self):
        self.driver.get('https://inventory.macobiz.net/index_inv.aspx?')
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.XPATH, '//span[text()="Requisition"]').click()
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.ID, 'Approve_Principal_Investigator_12').click()
        self.driver.implicitly_wait(10)
        it_url = self.driver.find_element(By.ID, 'Approve_Principal_Investigator_12').get_attribute('title')
        self.driver.implicitly_wait(10)
        it_acc.append(it_url)
        self.driver.get('https://inventory.macobiz.net/index_inv.aspx?')
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.XPATH, '//span[text()="Requisition"]').click()
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.ID, 'Approval_Accounts_13').click()
        self.driver.implicitly_wait(10)
        acc_url = self.driver.find_element(By.ID, 'Approval_Accounts_13').get_attribute('title')
        self.driver.implicitly_wait(10)
        it_acc.append(acc_url)

    def it_approval(self,id):
        self.driver.get(str(it_acc[0]))
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.XPATH, '//*[@placeholder="Search Request_No"]').send_keys(id)
        time.sleep(1)
        self.driver.find_element(By.ID, 'btnSearch').click()
        time.sleep(3)
        self.driver.find_element(By.XPATH,
                                 '//div[div[span[text()="' + str(id) + '"]]]/div[1]/input').click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, '(//div[@id="auto_div"]/div/div/div[1]/input)[1]').click()
        time.sleep(1)
        a = self.driver.find_element(By.XPATH, '(//div[@id="auto_div"]/div/div/div[1]/input)[1]').get_attribute('id')
        number = a.split('-')[1]
        self.driver.execute_script("window.open('https://inventory.macobiz.net/stock/ApproveRequsitions.aspx?Approveid=" + str(number) + "', '_blank');")
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[2])
        time.sleep(1)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
            time.sleep(1)
        except:
            pass
        self.driver.switch_to.window(tabs[0])
        self.driver.refresh()
        req.re_login()
        self.driver.switch_to.window(tabs[1])
    def account_approval(self,id):
        self.driver.get(str(it_acc[1]))
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.XPATH, '//*[@placeholder="Search Request_No"]').send_keys(id)
        time.sleep(1)
        self.driver.find_element(By.ID, 'btnSearch').click()
        time.sleep(3)
        self.driver.find_element(By.XPATH,'//div[div[span[text()="' + str(id) + '"]]]/div[1]/input').click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, '(//div[@id="auto_div"]/div/div/div[1]/input)[1]').click()
        time.sleep(1)
        a = self.driver.find_element(By.XPATH, '(//div[@id="auto_div"]/div/div/div[1]/input)[1]').get_attribute(
            'id')
        number = a.split('-')[1]
        self.driver.execute_script("window.open('https://inventory.macobiz.net/stock/ApproveRequsitionsIT.aspx?Approveid=" + str(number) + "', '_blank');")
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[2])
        time.sleep(1)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
            time.sleep(1)
        except:
            pass
        self.driver.switch_to.window(tabs[0])
        self.driver.refresh()
        req.re_login()
        self.driver.switch_to.window(tabs[1])






req = req_creation()
def req_creationf():
    req.link()
    req.create_request()
    req.both_url()
    req.it_approval(id=Requisition[0])
    req.account_approval(id=Requisition[0])
