import os
import time

import dotenv
import pytest
from sauseproject.pages import dashboard_page
from sauseproject.pages.dashboard_page import Dahboard_page
from sauseproject.pages.login_page import LoginPage
from sauseproject.utils import read_test_data, readconfig, allure_step
from tests.test_fristscript import test_data
import allure

# from sauseproject.utils import load_env_data
import logging

logging.basicConfig(format='%(name)s - %(asctime)s -  %(levelname)s - %(message)s')

logger = logging.getLogger(__name__)

test_data = read_test_data("testdata.csv")

allure.title("login test")
allure.label("login ss")
allure.description("testsing loggin test case")
@pytest.mark.smoke
@pytest.mark.logintestnew
@pytest.mark.regression
@pytest.mark.parametrize("row",test_data)
def test_login_test(setup,load_data,row):
        page = setup
        # page.pause()
        allure_step("statered test login")
        print("test case no",row['test case'])
        login_page = LoginPage(page)
        login_page.launch_url()
        logger.info("enter username test login")
        login_page.enter_username(row['username'])
        logger.info("statered test login")
        allure_step("enter password test login")
        login_page.enter_password(row['password'])
        allure_step("click ogin test login")
        login_page.click_login()
        time.sleep(2)
        dashboard_page=Dahboard_page(page)
        dashboard_page.assert_title(os.environ['title'])
        dashboard_page.logout()
        logger.info("ended test login")
        allure_step("end test login")
        print("test login_test is completed")

@pytest.mark.regression
@pytest.mark.checkout
# @pytest.mark.parametrize("username,password",[("standard_user","secret_sauce",)])
def test_login_checkout(load_data,setup):
    page = setup
    logger.info("states test checkout")
    login_page = LoginPage(page)
    login_page.launch_url()
    login_page.enter_username(os.environ['test_username'])
    login_page.enter_password(os.environ['password'])
    login_page.click_login()

    dashboard_page = Dahboard_page(page)
    # dashboard_page.add_product()
    # dashboard_page.click_checkout()
    # assert dashboard_page.verify_product_added()
    dashboard_page.logout()
    logger.info("endned test checckout")
    print("test checkout_test is completed")
