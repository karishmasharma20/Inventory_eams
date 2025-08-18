import time

from selenium.webdriver.support.select import Select

from Pages.requisition_page import req_creation,By,user_list,Requisition,req_creationf
class Po_without_requsition(req_creation):

    def link_w_req(self):
        self.driver.execute_script("window.open('https://inventory.macobiz.net/stock/PurchaseOrderwr.aspx', '_blank');")
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[1])
        self.navigate_to('stock/PurchaseOrderwr.aspx')
        self.i_wait(10)

    def create_purchase_order(self):
        po_number = self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_TxtBillNo').get_attribute('value')
        self.po_num.append(str(po_number))
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_txtlocation').send_keys('delhi')  # location
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_txtapt').send_keys('test')  # department/cost center
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_txtpartyname').send_keys('boat')  # vendore
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_txtdelvdate').send_keys(
            '06/30/2025')  # delivery date
        time.sleep(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_txtdelvloc').send_keys('delhi')  # delivery location
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_txtBillingloc').send_keys('delhi')
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.XPATH, '//table[@class="myGrid"]/tbody/tr[2]/td[3]/input').click()  # item name
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        unit = Select(self.driver.find_element(By.XPATH, '//table[@class="myGrid"]/tbody/tr[2]/td[7]/select'))
        time.sleep(1)
        unit.select_by_index(1)
        time.sleep(1)
        self.driver.find_element(By.XPATH, '//table[@class="myGrid"]/tbody/tr[2]/td[8]/input').send_keys(40)  # qty
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.XPATH, '//table[@class="myGrid"]/tbody/tr[2]/td[9]/input').send_keys(410)  # rate
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.XPATH, '//table[@class="myGrid"]/tbody/tr[2]/td[11]/input').send_keys(2)  # discount
        self.driver.implicitly_wait(10)
        tax_per = Select(self.driver.find_element(By.XPATH, '//table[@class="myGrid"]/tbody/tr[2]/td[14]/select'))  # Gst
        time.sleep(1)
        tax_per.select_by_index(1)
        self.driver.implicitly_wait(10)
        time.sleep(1)
        self.driver.find_element(By.XPATH, '//table[@class="myGrid"]/tbody/tr[2]/td[1]/span').click()
        time.sleep(1)
        self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_Button1').click()
        time.sleep(2)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            pass
po_without_req = Po_without_requsition()
# po_without_req.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])
# po_without_req.link_w_req()
# po_without_req.create_purchase_order()