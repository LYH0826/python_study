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

    def __init__(self, product: Product, num: int):
        self.__product = product
        self.__number = num
        self.__total_price = self.__product.product_price * self.__number

    def __str__(self):
        return (f'【商品名称：{self.__product.product_name}；商品单价：{self.__product.product_price}；'
                f'商品数量：{self.__number}；'
                f'商品小计：{self.__total_price}】')

    def __repr__(self):
        return self.__str__()
    @property
    def total_price(self):
        return self.__total_price

    @property
    def product(self):
        return self.__product

    @property
    def number(self):
        return self.__number

    @number.setter
    def number(self, value):
        self.__number = value
        self.__total_price = self.__product.product_price * self.__number


class ShoppingCart:
    __cart_item_dict: dict

    def __init__(self):
        self.__cart_item_dict = {}

    def add_item(self, pd: Product, num: int):
        cart_item = CartItem(pd, num)
        if pd.product_name in self.__cart_item_dict:
            cart_item = self.__cart_item_dict[pd.product_name]
            cart_item.number += num
        else:
            self.__cart_item_dict[pd.product_name] = cart_item

    @property
    def cart_item_dict(self):
        return self.__cart_item_dict

    def remove_item(self, product_name):
        if product_name not in self.__cart_item_dict:
            return None
        cart_item = self.__cart_item_dict.pop(product_name)
        return cart_item

    def get_total(self):
        total_price = 0
        for cart_item in self.__cart_item_dict.values():
            total_price += cart_item.total_price
        return total_price

    def show(self):
        print("序号    商品   单价  数量  小计")
        index_name_dict = {}
        for index, cart_item in enumerate(self.__cart_item_dict.values()):
            pp = cart_item.product
            index_name_dict[index + 1] = pp.product_name
            print(f'{index + 1}    {pp.product_name}    {pp.product_price}    {cart_item.number}    {cart_item.total_price}')
        print("-----------------------")
        print(f'总计: {self.get_total()}\n')
        return index_name_dict

def run():
    cart = ShoppingCart()
    product_list = [
        Product("可口可乐", 3),
        Product("山姆虾片", 25),
        Product("卫龙辣条", 10),
        Product("喜之郎果冻", 2),
        Product("汤达人泡面", 5),
        Product("蛋白粉", 300),
        Product("大白兔奶糖", 15)
    ]

    print("---------欢迎来到小卖部---------\n")
    while True:
        print("-----------------------")
        for index, p  in enumerate(product_list):
            print(f'序号[{index + 1}]---商品{p.product_name}---价格{p.product_price}')
        print("-----------------------")

        print("1. 添加商品到购物车")
        print("2. 删除购物车商品")
        print("3. 查看购物车")
        print("4. 退出\n")
        user_input = input("你要做什么：")
        if user_input.isnumeric():
            user_num = int(user_input)
        else:
            print("输入非法！")
            continue
        if user_num == 1:
            index = input("输入要添加的商品序号：")
            if index.isnumeric():
                index = int(index)
            else:
                print("输入非法！")
                continue
            item_num = input("输入要几个：")
            if item_num.isnumeric():
                item_num = int(item_num)
            else:
                print("输入非法！")
                continue
            if 0 < index <= len(product_list):
                cart.add_item(product_list[index - 1], item_num)
                print("添加成功！")
                cart.show()
        elif user_num == 2:
            index_name_dict = cart.show()
            index = input("你要删哪个：")
            if index.isnumeric():
                index = int(index)
            else:
                print("输入非法！")
                continue
            if index in index_name_dict:
                product_name = index_name_dict[index]
                res = cart.remove_item(product_name)
                if res:
                    print("删除成功！")
                else:
                    print("未找到该商品！")
            else:
                print("未找到该商品！")
            cart.show()
            continue
        elif user_num == 3:
            cart.show()
            continue
        elif user_num == 4:
            print("再见！")
            break

run()






