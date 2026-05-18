def fitness_result(cur, goal=50):
    if goal < 0:
        return True
    return cur >= goal


def main(project, days=7):
    sport_list = []
    print(f'====欢迎参加【{project}】的【{days}天】挑战赛！！====')
    for i in range(days):
        num = input(f'请输入【第{i + 1}天】的运动量: ')
        if num != '' and num.isnumeric():
            sport_list.append(int(num))
            continue
        print('输入非法 当日运动量视为0！')
    total = sum(sport_list)
    print()
    print(f'====挑战赛：【{project}】的【{days}天】健身总结====')
    avg = total / days
    print(f'完成总数：{total}次，每日平均值：{avg:.1f}次')
    goal = 100
    print(f'本次【{project}】的挑战目标为：{goal}次，您的完成次数为：{total}次')
    print('======挑战成功！======' if fitness_result(total, goal) else '=====挑战失败！======')


main('卧推')
