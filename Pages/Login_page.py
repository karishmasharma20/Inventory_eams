from Pages.Base_page import BasePage,By
import time
user_list = [{'User_id': 'sas@1', 'Pass': 'sas@1'}]

class Login(BasePage):


    def login(self,uid,passw):
        self.driver.get('https://eams.macobiz.net/login/userlogin.aspx')
        self.i_wait(1)
        self.driver.maximize_window()
        self.i_wait(1)
        self.driver.find_element(By.ID,'txtuser').send_keys(uid)
        time.sleep(1)
        self.driver.find_element(By.NAME,'txtpassword').send_keys(passw)
        time.sleep(1)

        self.driver.find_element(By.NAME,'btnlog').click()
        time.sleep(1)
        self.driver.find_element(By.NAME,'BtnStart')
        time.sleep(1)
        self.driver.find_element(By.ID,'BtnStart').click()
        time.sleep(1)
        self.driver.execute_script("alert(window.location.href)")
        time.sleep(1)
        alert = self.driver.switch_to.alert
        self.main_url.append(alert.text)
        self.main_url.append(alert.text)
        alert.accept()
        self.action.send_keys(self.Keys.TAB).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(2)
        self.action.send_keys(self.Keys.TAB).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.TAB).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.TAB).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(4)
    def re_login(self):
        self.action.send_keys(self.Keys.TAB).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(2)
        self.action.send_keys(self.Keys.TAB).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.TAB).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.TAB).perform()
        time.sleep(1)
        self.action.send_keys(self.Keys.ENTER).perform()
        time.sleep(4)




login_page = Login()
# login_page.login(uid= user_list[0]['User_id'],passw = user_list[0]['Pass'])