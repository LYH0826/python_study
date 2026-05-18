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
            if  int(user_num) == answer:
                break
            elif int(user_num) < answer:
                 user_num = input("小了，请继续：")
            else:
                user_num = input("大了，请继续：")
        if count == 1:
            print("一下子就猜对了 真厉害！")
        else:
            print(f"恭喜！猜对了！一共猜了{count}次")

start = input("请输入猜字范围（开始）: ")
end = input("请输入猜字范围（结束）: ")
guess = GuessNumber(start, end)
guess.run()