# 猜数字游戏
import random


class GuessNumber:

    def __init__(self, num_start, num_end):
        if num_start.isnumeric():
            self.__numStart = int(num_start)
        else:
            self.__numStart = 0
        if num_end.isnumeric():
            self.__numEnd = int(num_end)
        else:
            self.__numEnd = 0

    def get_random(self):
        return int(random.randint(self.__numStart, self.__numEnd))

    def run(self):
        answer = self.get_random()
        count = 0
        print("**********猜数字游戏开始啦！**********")
        print(f"已生成数字！范围在{self.__numStart}到{self.__numEnd}之间")
        user_num = input("请输入您认为的数字：")
        while True:
            if not user_num.isnumeric():
                user_num = input("请重新输入数字：")
                continue
            count += 1
            if int(user_num) == answer:
                break
            elif int(user_num) < answer:
                user_num = input("小了，请继续：")
            else:
                user_num = input("大了，请继续：")
        if count == 1:
            print("一下子就猜对了 真厉害！")
        else:
            print(f"恭喜！猜对了！一共猜了{count}次")


def guess_game_run():
    start = input("请输入猜字范围（开始）: ")
    end = input("请输入猜字范围（结束）: ")
    guess = GuessNumber(start, end)
    guess.run()


class Product:
    def __init__(self, name, price):
        self.__product_name = name
        self.__product_price = price

    @property
    def product_name(self):
        return self.__product_name

    @product_name.setter
    def product_name(self, name):
        self.__product_name = name

    @property
    def product_price(self):
        return self.__product_price

    @product_price.setter
    def product_price(self, price):
        self.__product_price = price


class CartItem:
    __number: int
    __product: Product
    __total_price: float

    def __int__(self, product: Product, num):
        self.__product = product
        self.__number = num
        self.__total_price = self.__product.product_price() * self.__number

    @property
    def total_price(self):
        return self.__total_price

    @property
    def number(self):
        return self.__number

    @number.setter
    def number(self, value):
        self.__number = value
        self.__total_price = self.__product.product_price() * self.__number


class ShoppingCart:
    __cart_item_dict: dict

    def __int__(self):
        __cart_item_dict = {}

    def add_item(self, product: Product, num: int):
        cart_item = CartItem(product, num)
        # if (self.__cart_item_dict.)
        self.__cart_item_dict[product.product_name] = cart_item
