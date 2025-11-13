#mudules
from random import randint

class CountryMaking:
    country_num = 0
    #mine & saves
    def __init__(self):
        self.united = None
        self.farm, self.oil_mine, self.barracks = randint(1, 3), randint(0, 3), randint(0, 3)
        self.wheat, self.oil, self.rocket = randint(1, 3), randint(0, 3), randint(0, 3)
        self.coin = randint(0, 4)

    def MakingCountry(self, country_number):
        self.country_num = country_number
        for i in range(self.country_num):
                globals()[f"country_{i+1}"] = self
        return "successful"

class EmpireOptions:
    year = 1
    if year == 1:
        print("""Year 1 started...
__________________________""")
    else:
        pass
    def CoinGiving(self, country_name, wheat_num=0, oil_num=0, rocket_num=0):
        coin_receiver = globals()[country_name]
        #receiving proccess
        if wheat_num+oil_num+rocket_num >= 3 and receiver.wheat >= wheat_num and receiver.oil >= oil_num and receiver.rocket >= rocket_num:
            coin_receiver.coin += ((wheat_num+oil_num+rocket_num)//3)
            coin_receiver.wheat -= wheat_num
            coin_receiver.oil -= oil_num
            coin_receiver.rocket -= rocket_num
            return "successful"
        else:
            return "you didn't pay/have enugh save(s)"

    def ShowingInfo(self, country_name):
        name_country = globals()[country_name]
        #show mine & save
        return f"""{country_name} saves & mines:
        farm:{name_country.farm}, oil mine:{name_country.oil_mine}, barracks:{name_country.barracks}
        wheat:{name_country.wheat}, oil:{name_country.oil},rocket:{name_country.rocket}
        united country : {name_country.united}
        coin:{name_country.coin}
            ===================================================="""

    def FactoryMaking(self, country_name, factory_name):
        maker = globals()[country_name]
        if maker.coin >= 3:
            setattr(maker, factory_name, getattr(maker, factory_name)+1)
            maker.coin -= 3
            return "successful"
        else:
            return "no enough coin!"

    def ExchangingSaves(self, buyman, shop_man, buyman_product, shop_man_product):
        #byer & seller
        buyer = globals()[buyman]
        buyer_product = getattr(buyer, buyman_product)
        seller = globals()[shop_man]
        seller_product = getattr(seller, shop_man_product)
        #adding_process
        setattr(buyer, shop_man_product, seller_product+1)
        setattr(seller, buyman_product, buyer_product+1)
        #cutting_proccess
        setattr(buyer, buyman_product, buyer_product-1)
        setattr(seller, shop_man_product, seller_product-1)
    
    def UniyingCountries(self, First_country, Second_country):
        # getting country object
        first_country = globals()[First_country]
        second_country = globals()[Second_country]
        #uniting proccess
        if first_country.coin >= 2 and second_country.coin >= 2:    
            if first_country.united == None and second_country.united == None:
                first_country.united = Second_country
                second_country.united = First_country
                first_country.coin -= 2
                second_country.coin -= 2
                return "successfull"
            else:
                return "you have another united!"
        else:
            return "no enugh coins"

    def Attacking(self, attack_country, aimed_country):
        attacker = globals()[attack_country]
        defender = globals()[aimed_country]
        # proccess
        if attacker.rocket >= 5 + defender.rocket:
            attacker.farm += defender.farm
            attacker.oil_mine += defender.oil_mine
            attacker.barracks += defender.barracks
            del globals()[aimed_country]
            return "successfull attack"
        else:
            return "no enugh rocket for attacker"
    
    def GoingNextYear(self):
        self.year += 1
        save_mine = {"farm":"wheat", "oil_mine":"oil", "barracks":"rocket"}
        for country_number in range(CountryMaking().country_num):
            self.ShowingInfo(f"country_{country_number+1}")
            country_name = globals()[f"country_{country_number+1}"]
            for product in save_mine:
                #getting
                save_num = getattr(country_name, save_mine[product])
                mine_num = getattr(country_name, product)
                #setting
                setattr(country_name, save_mine[product], save_num + mine_num)


        return f"""year {self.year} started...
_________________________"""
