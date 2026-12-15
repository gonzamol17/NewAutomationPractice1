import time
import pytest
import unittest
import sys
import os
from POM.RegistrationPage import RegistrationPage
from Utils.BaseClass import BaseClass
sys.path.append(os.path.join(os.path.dirname(__file__),"..",".."))
from POM.HomePage import HomePage
from POM.LoginPage import LoginPage


class TestCreateNewUserWithDictionary(BaseClass):

    def test_CreateNewUserWhitDictionary (self, getdata):
        driver = self.driver
        hp = HomePage(driver)
        time.sleep(3)
        hp.select_SignIn()
        lp = LoginPage(driver)
        time.sleep(3)
        lp.create_NewUser("Nicolas", "Nicolas.Molina@hotmail.com")
        time.sleep(3)
        rp = RegistrationPage(driver)
        rp.complete_FormNewUser(getdata["gender"], getdata["password"], getdata["day"], getdata["month"],
                                getdata["year"], getdata["firstname"], getdata["lastname"],
                                getdata["address"], getdata["country"], getdata["state"], getdata["city"],
                                getdata["zip"], getdata["mobile"])
        assert "ACCOUNT CREATED!" == rp.verify_AccountCreatedSuccessfully()
        rp.select_BtnContinue()
        time.sleep(3)
        print("Se creó exitosamente la cuenta del usuario " + getdata["firstname"]+" "+getdata["lastname"])






    @pytest.fixture(params=[{"gender":"Mr", "password":"Maestruli10", "day":"17", "month":"May",
                             "year": "1979", "firstname": "Nicolas", "lastname": "Molina", "address": "Luna 17",
                             "country": "Australia", "state": "Cordoba", "city": "Cordoba", "zip": "4354",
                             "mobile": "324323424"}])
    def getdata(self, request):
        return request.param

