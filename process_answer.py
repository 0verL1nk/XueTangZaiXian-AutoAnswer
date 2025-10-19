import re
def process_answer():
    # 读取文件
    with open('./answer.txt', 'r') as file:
        lines = file.readlines()

    # 结果数组
    results = []

    for line in lines:
        # 去除两端的空白字符
        line = line.strip()

        # 跳过空行
        if not line:
            continue

        # 跳过仅包含一、二、三等汉字数字的行
        if re.match(r'^[一二三四五六七八九十]+$', line):
            continue

        # 去除行首的编号，如 '1、'
        line = re.sub(r'^\d+、\s*', '', line)

        # 提取所有类似 '1.A' 或 '1.正确' 的部分
        answers = re.findall(r'\d+\.(\w+|正确|错误)', line)

        # 处理'正确'和'错误'
        processed_answers = []
        for answer in answers:
            if answer == '正确':
                processed_answers.append(1)
            elif answer == '错误':
                processed_answers.append(0)
            else:
                processed_answers.append(answer)

        # 将处理后的答案添加到结果数组
        results.append(processed_answers)
    return results
# 打印结果数组
# for result in results:
#     print(result)
