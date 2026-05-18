ques1, answer1 = '👧钰婷是不是懒觉啊👧？（输入 是 或 否）\n', '是'
ques2, answer2 = '🐱阿丸是不是懒觉啊猫咪🐱？（输入 是 或 否）\n', '是'
ques3, answer3 = '👧钰婷和阿丸谁更懒觉上一筹🐱？（输入 钰婷 或 阿丸）\n', '钰婷'

max_level = 3
max_tries = 3
is_over = False

print("===🎊🎊欢迎来到懒觉啊答题环节🎊🎊===\n")
for level in range(1, max_level + 1):
    print(f"=====🎆🎆🎆第{level}关🎆🎆🎆=====")
    if level == 1:
        curQuestion, curAnswer = ques1, answer1
    elif level == 2:
        curQuestion, curAnswer = ques2, answer2
    else:
        curQuestion, curAnswer = ques3, answer3
    cur_tries = 1
    while cur_tries <= max_tries:
        usr_answer = input(curQuestion)
        if usr_answer == curAnswer:
            print("回答正确！")
            break
        elif not (usr_answer == '是' or usr_answer == '否') and level < 3:
            print("💢不审题的懒觉啊！只能输入 是 或者 否! 重新回答！💢")
        elif not (usr_answer == '阿丸' or usr_answer == '钰婷') and level == 3:
            print("💢不审题的懒觉啊！只能输入 阿丸 或者 钰婷! 重新回答！💢")
        elif usr_answer == '':
            print("💢咋输入空？给我重新回答！💢")
        elif usr_answer == 'q':
            is_over = True
            print('👋退出！')
            break
        else:
            if cur_tries == max_tries:
                print('😠废物! 结束了😠')
                is_over = True
                break
            else:
                print(f'🤭错了！你还有{max_tries - cur_tries}次机会重新回答🤭')
                cur_tries += 1
                continue
    if is_over:
        break
if not is_over:
    print("🎉🎉🎉全对！牛逼 你是大懒觉🎉🎉🎉")
