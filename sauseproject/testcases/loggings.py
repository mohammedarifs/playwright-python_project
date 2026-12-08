import json
import time


# import logging
#
# logging.basicConfig(level=logging.DEBUG, filename='./sample/logs.log', filemode='w',
#                     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
#
#
# logging.log(1,"starting logging")
# logging.error("error code")
# logging.warning("step failed")
# logging.exception("exception accured")
# logging.info("Logging my 2 steps")
# logging.info("Logging my 3 steps")


# def test_get_tabs(page):
#     page.goto("https://demoqa.com/tabs")
#
#     page.locator(".text-center").highlight()
#     time.sleep(2)
    # tabs =page.locator("#demo>li").all_text_contents()
    # for tab in tabs:
    #     print("tab name is ",tab)
data = '{"name": "test_firstcase","description": "This is a test case for login functionality"}'

    #open(file)
with open("../testdata/data.json","r",encoding='utf-8') as f:
    data_value = json.load(f)
print(data_value)







