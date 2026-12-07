import base64
import csv
from configparser import ConfigParser
import os
from pathlib import Path
from typing import Dict, List
import allure
current_dir = Path(__file__).resolve().absolute().parent.parent

def readconfig(section, key):
    config = ConfigParser()
    # 1. Get the absolute directory path of THIS configReader.py file

    # 2. Join it with your ini filename to get the exact absolute path
    config_path = os.path.join(current_dir,"DemoProject/testdata", 'conf.ini')
    config.read(config_path)
    return config.get(section, key)


def read_test_data(file_path:str)->List[Dict[str, str]]:
    file = os.path.join(current_dir, "sauseproject\\testdata", file_path)
    with open(file,encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        print(reader)
        return  [row for row in reader]
        # listnew =[]
        # for i in reader:
        #     listnew.append(i)
#

# read_test_data("testdata.csv")
#
# print(read_test_data("testdata.csv"))



# textfile = "C:/Users/ADMIN/pythonseleniumbatch/newpython/sauseproject/testdata/textfile.txt"
# with open(textfile,encoding='utf-8') as text:
#     lines = text.readlines()
#     for line in lines:
#         print(line,end="")


def decode_data(value):
    return base64.b64decode(value.encode("utf-8")).decode("utf-8")

def encode_data(value):
    return base64.b64encode(value.encode("utf-8")).decode("utf-8")


encode_value = encode_data("standard_user")

print(decode_data(encode_value))

def allure_step(description):
    with allure.step(description):
        pass

# def load_element(method,page,element):
#     match method:
#         case "placeholder":
#             page.placeholder(element)
#         case "role":
#             page.get_by_role(element)
#     locators = page.locator(element)
#     locators.highlight()
#     return locators