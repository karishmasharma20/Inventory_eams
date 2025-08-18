import time

from pycparser.ply.ctokens import t_TIMES

from Pages.cost_anlysis import cost_an,req_creationf,By,Requisition,user_list
grn = []

class po_all_page(cost_an):

    def link_create_all(self):
        # self.driver.execute_script('window.open("https://inventory.macobiz.net/stock/PurchaseOrderForm.aspx");')
        # tabs2 = self.driver.window_handles
        # self.driver.switch_to.window(tabs2[1])
        self.navigate_to('stock/PurchaseOrderForm.aspx')

    def crate_po(self):
        self.driver.implicitly_wait(5)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_req_no_1').send_keys(Requisition[0])#
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        purchase_no = self.driver.find_element(By.ID, 'ctl00_ContentPlaceHolder1_TxtBillNo').get_attribute('value')
        time.sleep(1)
        self.po_num.append(str(purchase_no))
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtBillingloc').click() # billing location
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtpartyname').send_keys()#'classic')#vendor
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        # self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtdelvdate').send_keys('06/30/2025')# date
        self.driver.execute_script("""let today = new Date();
            let dd = String(today.getDate()).padStart(2, '0');
            let mm = String(today.getMonth() + 1).padStart(2, '0'); // Months are zero-based
            let yyyy = today.getFullYear();
            
            let formattedDate = `${dd}/${mm}/${yyyy}`;
            $('#ctl00_ContentPlaceHolder1_txtdelvdate').val(formattedDate);
            """)
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtdelvloc').click() # delivery location
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//input[@name="ctl00$ContentPlaceHolder1$capop"]').click()  # copex
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_BtnSave').click()
        time.sleep(1)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            pass
        time.sleep(2)
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[0])
        self.driver.refresh()
        po_all.re_login()
        self.driver.switch_to.window(tabs[1])



    def create_grn_all(self):
        self.navigate_to('stock/PurchaseReceive.aspx')
        time.sleep(2)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_txtpoid').send_keys(str(self.po_num[0]))
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        grn_no = self.driver.find_element(By.ID,'ctl-10_ContentPlaceHolder1_txtgrno').get_attribute('value')
        time.sleep(1)
        grn.append(grn_no)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_BtnSave').click()

    # def asset_post_all(self):
    #



po_all = po_all_page()
# po_all.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])
# req_creationf()
# po_all.link_quote_required()
# po_all.quote_creation()
# po_all.recieve_link()
# po_all.quotation_recieve()
# po_all.link_cost()
# po_all.rate_cost_analysis()
# po_all.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])
# po_all.admin_app()
# po_all.link_create_all()
# po_all.crate_po()
# po_all.create_grn_all()
