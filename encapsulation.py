class abc():

    def __init__(self, maxprice):
        self.__maxprice = maxprice

    def sell(self):
        print(f"Selling price: {self.__maxprice}")

    def setMaxPrice(self,price):
        self.__maxprice = price

ob = abc(900)
ob.sell()

ob.__maxprice = 1200
ob.sell()

ob.setMaxPrice(1200)
ob.sell()