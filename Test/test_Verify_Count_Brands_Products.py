import time
import pytest
import unittest
import sys
import os
from Utils.BaseClass import BaseClass
sys.path.append(os.path.join(os.path.dirname(__file__),"..",".."))
from POM.HomePage import HomePage
from POM.LoginPage import LoginPage


class TestCountBrandProducts(BaseClass):

    def test_Count_Brands_Products(self):
        driver = self.driver
        hp = HomePage(driver)
        time.sleep(3)
        self.driver.execute_script("window.scrollTo(0, 600)")
        #hp.scrollDownUntilBrandProducts()
        time.sleep(3)
        products = hp.getAllBrandProducts()
        print("\n")
        print("La Cantidad total de Brands mostradas es: "+str(len(hp.getAllBrandProducts())))
        print("Estos son las Cantidades Disponibles para cada Brand:")
        for i in products:
            print(i.text)

