import time
from selenium import webdriver
from selenium.webdriver import ActionChains

from Pages.Quotation_required import quotation_create_recieve,By,Requisition,user_list,req_creationf


class cost_an(quotation_create_recieve):

    def link_cost(self):
        # self.driver.execute_script('window.open("https://inventory.macobiz.net/stock/CostCompare.aspx");')
        # tabs2 = self.driver.window_handles
        # self.driver.switch_to.window(tabs2[1])

        self.navigate_to('stock/CostCompare.aspx')
    def rate_cost_analysis(self):
        self.i_wait(10)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_req_no').send_keys(str(Requisition[0]))
        time.sleep(1)
        self.action.send_keys(self.Keys.DOWN).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(1)
        self.driver.find_element(By.ID,'ctl00_ContentPlaceHolder1_GridView1_ctl02_chkprice').click()
        time.sleep(1)
        self.driver.find_element(By.XPATH,'//*[@value="Save"]').click()
        time.sleep(5)
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            pass
        time.sleep(3)
        self.driver.quit()
        time.sleep(5)
        self.driver = webdriver.Chrome()
        self.action = ActionChains(self.driver)
        # cost.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])
        time.sleep(1)

    def admin_app(self):
        self.driver.execute_script(
            "window.open('https://inventory.macobiz.net/stock/purchase_approval.aspx', '_blank');")
        # self.driver.get('https://inventory.macobiz.net/stock/purchase_approval.aspx')
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[1])
        time.sleep(2)
        self.driver.implicitly_wait(10)
        time.sleep(3)
        try:
            alert = self.driver.switch_to.alert
            print(alert.text)
            alert.accept()
        except:
            print('no alert')
        self.driver.find_element(By.XPATH, '//tr[td[span[text()="' + str(Requisition[0]) + '"]]]/td[14]/input[2]').click()
        time.sleep(2)

cost = cost_an()
# cost.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])
# cost.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])
# req_creationf()
# cost.link_quote_required()
# cost.quote_creation()
# cost.recieve_link()
# cost.quotation_recieve()
# cost.link_cost()
# cost.rate_cost_analysis()

