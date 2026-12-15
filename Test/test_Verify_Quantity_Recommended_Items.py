import time
import pytest
import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__),"..",".."))
from POM.HomePage import HomePage
from Utils.BaseClass import BaseClass


class TestQuantityRecommendedItems(BaseClass):

    def test_Quantity_Recommended_Items(self):
        driver = self.driver
        hp = HomePage(driver)
        self.driver.execute_script("window.scrollTo(0, 7500)")
        time.sleep(3)
        print("Se está visualizando el label "+hp.getRecommededItemTitle())
        cantidad = len(hp.getAllRecommendedItems())
        names = hp.getAllRecommendedItems()
        print("La cantidad de items listado en Recommended Items es: "+str(cantidad))
        n = 1
        m = 1
        b = 1
        for i in names:

            if n <= 3:

              aux = hp.getNameRecommendedItems1(n).text
              print(aux)
              n = n+1


            else:
              hp.selectNextItem()
              time.sleep(2)
              aux1 = hp.getNameRecommendedItems1(m).text
              m = m+1
              print(aux1)








