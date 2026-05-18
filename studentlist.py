studentList = []
print(dict)
def main(excellent_score = 80, pass_score = 60):
    print("====学生成绩统计分析系统====")
    while True:
        result = input("请录入学生成绩（输入q结束录入）：")
        if result == "q":
            break
        elif result.isnumeric():
            studentList.append(int(result))
        else:
            print("输入非整数 请重新录入！")
    print(f'\n====录入完毕，输出统计分析结果！====')
    if not studentList:
        print("未输入任何学生成绩 系统退出!")
        return
    studentList_len = len(studentList)
    maxScore = max(studentList)
    minScore = min(studentList)
    avgScore = sum(studentList) / studentList_len
    print(f'学生录入成绩列表为：{studentList}')
    print("=======报告=======")
    print(f'1. 这份成绩中，最高分为：{maxScore}，最低分为{minScore}，平均成绩是：{avgScore:.1f}')
    excellent_student = 0
    pass_student = 0
    for score in studentList:
        if score >= excellent_score:
            excellent_student += 1
        if score > pass_score:
            pass_student += 1
    excellent_percent = excellent_student / studentList_len * 100
    pass_percent = pass_student / studentList_len * 100
    print(f'2. 这份成绩中，优秀人数为：{excellent_student}，优秀率为{excellent_percent:.2f}%')
    print(f'3. 这份成绩中，合格人数为：{pass_student}，合格率为{pass_percent:.2f}%')

main()
