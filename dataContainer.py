# 列表去重并排序
input_nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
set_nums = set(input_nums)
print(f'第一题：列表去重并排序\n{sorted(set_nums)}\n')

# 统计单词出现次数
input_str = "Hello world hello Python hello"
word_list = input_str.split(' ')
str_dict = {}
for word in word_list:
    word_wrapper = word.lower()
    if word_wrapper in str_dict:
        str_dict[word_wrapper] += 1
    else:
        str_dict[word_wrapper] = 1
print(f'第二题：统计单词出现次数\n{str_dict}\n')

# 两个字典合并
input_dict1 = {'a': 10, 'b': 20}
input_dict2 = {'b': 30, 'c': 40}
union_dict = input_dict1.copy()
for key, value in input_dict2.items():
    if key in union_dict:
        union_dict[key] += value
    else:
        union_dict[key] = value
print(f'第三题：两个字典合并\n{union_dict}\n')

# 列表嵌套扁平化 只处理一层嵌套
input_list = [1, [2, 3], 4, [5, 6, 7], 8, [9, 10, [11, 12], 13]]
res_list = []
res_list1 = []


# 全部处理 扁平化处理列表
def flattening_treatment_list(arr):
    for ele in arr:
        if isinstance(ele, list) and len(arr) > 0:
            flattening_treatment_list(ele)
        else:
            res_list.append(ele)


flattening_treatment_list(input_list)
print(f'第四题：列表嵌套扁平化\n{res_list}')

# 只处理一层
for item in input_list:
    if isinstance(item, list):
        for i in item:
            res_list1.append(i)
    else:
        res_list1.append(item)
print(f'第四题(只处理一层)：列表嵌套扁平化\n{res_list1}\n')

# 找出两个列表的交集和差集
input_list1 = [1, 2, 3, 4, 5]
input_list2 = [4, 5, 6, 7, 8]
res_set1 = set(input_list1)
res_set2 = set(input_list2)
print(
    f'第五题：找出两个列表的交集和差集\n'
    f'交集：{res_set1 & res_set2}\n'
    f'差集（只在第一个列表中的元素）：{res_set1.difference(res_set2)}\n'
    f'差集：{res_set1 ^ res_set2}\n'
)

# 学生成绩统计
input_scores = {
    '张三': [85, 90, 78],
    '李四': [92, 88, 95],
    '王五': [78, 85, 80]
}
res_dict = {}
for name, scores in input_scores.items():
    res_dict[name] = round(sum(scores) / len(scores), 2)
stu_name = max(res_dict, key=res_dict.get)
print(f'第六题：学生成绩统计\n结果为：{res_dict}\n其中最高平均分的学生是{stu_name}, 成绩是{res_dict[stu_name]}\n')

# 实现 LRU 缓存（最近最少使用）
# TODO 学完面向对象回来做
print(f'第七题：实现 LRU 缓存（最近最少使用）\n{res_list}')
