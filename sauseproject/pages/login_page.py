from logging import exception

import allure

url = "https://www.saucedemo.com/"
import logging

class LoginPage:
    def __init__(self,page):
        self.page = page
        self.username  = "[name='user-name']"
        self.password = "Password"
        self.login = "Login"

    def launch_url(self):
        try:
            self.page.goto(url)
            logging.info("lauched url")
        except Exception as e:
            logging.exception("failed to lauch url ",e)
            raise

    def enter_username(self,username):
        try:
            username_ele = self.page.locator(self.username)
            username_ele.fill(username)
            username_ele.highlight()
        except:
            print("error")

    def enter_password(self,password):
        try:
            self.page.get_by_placeholder(self.password).fill(password).highlight()
        except Exception as e:
            print("failed whie entering pasword",e)

    def click_login(self):
        try:
            login_ele = self.page.locator("#login-button")
            login_ele.highlight()
            login_ele.click(timeout=1000)

        except Exception as e:

            allure.attach(self.page.screenshot(full_page=True),
                          name="Login Failed",
                          attachment_type=allure.attachment_type.PNG)
            logging.warning("logging failed")
            assert False
