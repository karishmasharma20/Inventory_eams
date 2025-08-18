import time
from Pages.requisition_page import req_creation,By,user_list,Requisition,req_creationf
grn = []
class Po_without_quote(req_creation):

    def link_w(self):
        # self.driver.execute_script("window.open('https://inventory.macobiz.net/stock/PurchaseOrderForm_wq1.aspx', '_blank');")
        # tabs = self.driver.window_handles
        # self.driver.switch_to.window(tabs[1])
        self.navigate_to('stock/PurchaseOrderForm_wq1.aspx')
        self.i_wait(10)
    def create_po_without(self):
        self.driver.refresh()
        self.i_wait(10)
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtreq').send_keys(str(Requisition[0]))#str(
        # Requisition[0])
        time.sleep(5)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(2)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        po_number = self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_TxtBillNo').get_attribute('value')
        self.po_num.append(str(po_number))
        self.driver.execute_script("$('#ctl00_ContentPlaceHolder1_txtdelvdate').val('14/07/2025')")
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtdelvloc').send_keys('delhi') # delivery location
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtBillingloc').send_keys('delhi')# billing location
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtpartyname').send_keys('AD')#vendor
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.NAME,'ctl00$ContentPlaceHolder1$capop').click()
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_BtnSave').click()
        time.sleep(3)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            pass
        time.sleep(2)
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[0])
        self.driver.refresh()
        po_without.re_login()
        self.driver.switch_to.window(tabs[1])
    def create_grn_po_without_request(self):
        self.navigate_to('stock/PurchaseReceive.aspx')
        time.sleep(2)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtpoid').send_keys(str(self.po_num[0]))
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        grn_no = self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtgrno').get_attribute('value')
        time.sleep(1)
        grn.append(grn_no)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_BtnSave').click()
        time.sleep(10)
po_without = Po_without_quote()
po_without.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])
req_creationf()
po_without.link_w()
po_without.create_po_without()
po_without.create_grn_po_without_request()







