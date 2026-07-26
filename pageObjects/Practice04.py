import pytest
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class Practice04:

    def __init__(self, driver):
        self.driver = driver

    SKincareH = (By.XPATH, "//a[@href='https://automationteststore.com/index.php?rt=product/category&path=43']")
    EyeC = (By.XPATH, "//a[@href='https://automationteststore.com/index.php?rt=product/category&path=43_47']")
    EyeProduct = (By.XPATH, "//a[@title='Absolue Eye Precious Cells']")
    ProductList = (By.XPATH, "//a[@class='productname']")
    PPrice = (By.XPATH, "//span[@class='total-price']")
    Cart = (By.XPATH, "//a[@class='cart']")
    Aval = (By.XPATH, "//ul[@class='productinfo']//span[text()='Availability:']/parent::li")
    Model = (By.XPATH, "//ul[@class='productinfo']//span[text()='Model:']/parent::li")
    UpQunt = (By.ID, "cart_quantity66")
    ClickUp = (By.CSS_SELECTOR, "Button[title='Update']")
    FinalA = (By.XPATH, "//table[@class='table table-striped table-bordered']//td[text()='$114.00']")

    def SkinCareHover(self):
        SkinHover = ActionChains(self.driver)
        hover01 = self.driver.find_element(*Practice04.SKincareH)
        return SkinHover.move_to_element(hover01)

    def SelectEyeB(self):
        wait = WebDriverWait(self.driver, 10)
        return wait.until(EC.element_to_be_clickable(self.EyeC))

    def SelectProduct(self):
        return self.driver.find_element(*Practice04.EyeProduct)

    def SelectSubProduct(self):
        PList = self.driver.find_elements(*Practice04.ProductList)
        print(PList)
        for product in PList:
            if product.text == "Total Moisture Facial Cream":
                product.click()
                break
        return

    def TotalPrice(self):
        wait = WebDriverWait(self.driver, 10)
        return wait.until(
            EC.visibility_of_element_located(Practice04.PPrice)
        )
    def AddtoCart(self):
        return self.driver.find_element(*Practice04.Cart)

    def Pagescroll(self):
        return self.driver.execute_script("window.scrollBy(0, 500);")

    def AvalCheck(self):
        return self.driver.find_element(*Practice04.Aval)

    def ModelCheck(self):
        return self.driver.find_element(*Practice04.Model)

    def UpdateQunt(self):
        return self.driver.find_element(*Practice04.UpQunt)

    def UpdateBut(self):
        return self.driver.find_element(*Practice04.ClickUp)

    def FinalAmount(self):
        return self.driver.find_element(*Practice04.FinalA)

















