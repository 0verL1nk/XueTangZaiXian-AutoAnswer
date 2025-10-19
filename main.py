# Written By 0VerL1nk

import base64
import io
import time
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from PIL import Image
import matplotlib.pyplot as plt
import process_answer

# 作业网址
homework_url = 'https://course.hitsz.edu.cn/pro/lms/BMrkCZUnBsi/17121246/homework/'

# GET作业id
url1 = 'https://course.hitsz.edu.cn/mooc-api/v1/lms/learn/course/schedule?cid=17121246&sign=BMrkCZUnBsi&term=latest&uv_id=2734'
data1 = {
    'cid': '17121246',
    'sign': 'BMrkCZUnBsi',
    'term': 'latest',
    'uv_id': '2734',
}
header = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Encoding': 'gzip, deflate, br, zstd',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Connection': 'keep-alive',
    'Host': 'course.hitsz.edu.cn',
    'Platform-Id': '3',
    'Referer': 'https://course.hitsz.edu.cn/pro/lms/BMrkCZUnBsi/17121246/studycontent',
    'Sec-Ch-Ua': '"Microsoft Edge";v="125", "Chromium";v="125", "Not.A/Brand";v="24"',
    'Sec-Ch-Ua-Mobile': '?0',
    'Sec-Ch-Ua-Platform': '"Windows"',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'University-Id': '2734',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edg/125.0.0.0',
    'X-Csrftoken': 'znhmaROR0f7jRRRvzTVPDBaQxtVRP2Pn',
    'Xtbz': 'cloud',

}
chrome_options = Options()
login_url = 'https://course.hitsz.edu.cn'
answers = process_answer.process_answer()


# chrome_options.add_argument("--headless")  # 启用无头模式

def QR_code(driver):
    wait = WebDriverWait(driver, 10)
    title_div = wait.until(
        EC.presence_of_element_located((By.XPATH, "//div[@class='title' and contains(text(), '微信扫码登录')]"))
    )
    # 在 'title' div 下找到 'qr-wrap' 的 img 元素
    qr_img = title_div.find_element(By.XPATH, ".//following-sibling::div[@class='qr-wrap']//img")

    # 提取 img 元素的 src 属性（base64 编码）
    img_src = qr_img.get_attribute("src")

    # 检查是否是 base64 编码
    if img_src.startswith("data:image"):
        # 提取 base64 数据部分
        base64_data = img_src.split(',')[1]

        # 解码 base64 数据
        img_data = base64.b64decode(base64_data)

        # 将解码后的图片数据转换为 PIL Image 对象
        image = Image.open(io.BytesIO(img_data))

        # 显示图片
        plt.imshow(image)
        plt.axis('off')
        plt.show()

        # 等待用户扫码完成
        input("请扫描二维码后按回车键继续...")


def login():
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(30)
    driver.maximize_window()
    driver.get(login_url)
    login_class = 'login-btn'
    login_btn = WebDriverWait(driver, 30, 0.5).until(
        EC.presence_of_element_located((By.CLASS_NAME, login_class)))
    login_btn.click()
    QR_code(driver)
    return driver


def run(key, index, driver):
    if answers[index][0] == 1 or answers[index][0] == 0:
        judge(key, index, driver)
    else:
        choice(key, index, driver)
    pass


# 下一题的xpath
next_xpath = '//*[@id="app"]/div[2]/div[2]/div[2]/div/div[1]/div[2]/div/div[2]/div[2]/div/div[3]/div/ul/li/button'
# 提交的Xpath
sub_xpath = '//*[@id="app"]/div[2]/div[2]/div[2]/div/div[1]/div[2]/div/div[2]/div[2]/div/div[2]/div/ul/li/span/button'


def judge(key, index, driver):
    try:
        # 访问目标网页
        driver.get(homework_url + str(key))  # 替换为你的网页 URL
        sub = driver.find_element(By.XPATH, sub_xpath)
        nxt = driver.find_element(By.XPATH, next_xpath)

        # 等待页面加载完成
        wait = WebDriverWait(driver, 10)

        for answer in answers[index]:
            # 等待当前题目加载并确保选项可见
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".list-inline .el-radio")))

            if sub.text.count('已提交'):
                nxt.click()
                time.sleep(1)
                continue
            # 根据答案选择正确的选项
            if answer:
                # 找到 "正确" 选项
                correct_option = driver.find_element(By.CSS_SELECTOR, '.el-radio input[value="true"]')
                correct_option_label = correct_option.find_element(By.XPATH, "../..")
            else:
                # 找到 "错误" 选项
                incorrect_option = driver.find_element(By.CSS_SELECTOR, '.el-radio input[value="false"]')
                incorrect_option_label = incorrect_option.find_element(By.XPATH, "../..")

            # 点击选择的选项
            option_to_click = correct_option_label if answer else incorrect_option_label
            option_to_click.click()
            time.sleep(1)  # 添加延迟，使选择看起来更自然

            # # 等待提交按钮变为可点击状态
            # submit_button = wait.until(
            #     EC.element_to_be_clickable((By.XPATH, "//button[span[text()='提交']]"))
            # )
            # submit_button = driver.find_element(By.XPATH, sub_xpath)
            if "is-disabled" not in sub.get_attribute("class"):
                # 提交按钮可用，点击提交
                sub.click()
                # 等待页面跳转到下一题
                time.sleep(2.5)
                # wait.until(EC.staleness_of(submit_button))
            else:
                # 提交按钮不可用，可能已经回答过，尝试点击“下一题”按钮
                next_button = driver.find_element(By.XPATH, next_xpath)
                if "is-disabled" not in next_button.get_attribute("class"):
                    next_button.click()
                    # 等待页面跳转到下一题
                    time.sleep(1)
                    # wait.until(EC.staleness_of(next_button))
                else:
                    # "下一题"按钮也不可点击，说明已经是最后一题，退出循环
                    print("已到最后一题")
                    break
        # driver.close()
    except Exception as e:
        print(e)


# 选项Xpath
A_Xpath = '//*[@id="app"]/div[2]/div[2]/div[2]/div/div[1]/div[2]/div/div[2]/div[1]/div[1]/div/div/div[2]/div/ul/li[1]'
B_Xpath = '//*[@id="app"]/div[2]/div[2]/div[2]/div/div[1]/div[2]/div/div[2]/div[1]/div[1]/div/div/div[2]/div/ul/li[2]'
C_Xpatn = '//*[@id="app"]/div[2]/div[2]/div[2]/div/div[1]/div[2]/div/div[2]/div[1]/div[1]/div/div/div[2]/div/ul/li[3]'
D_Xpatn = '//*[@id="app"]/div[2]/div[2]/div[2]/div/div[1]/div[2]/div/div[2]/div[1]/div[1]/div/div/div[2]/div/ul/li[4]'
choices = {
    'A': A_Xpath,
    'B': B_Xpath,
    'C': C_Xpatn,
    'D': D_Xpatn
}


def choice(key, index, driver):
    try:
        driver.get(homework_url + str(key))  # 替换为你的网页 URL
        sub = driver.find_element(By.XPATH, sub_xpath)
        nxt = driver.find_element(By.XPATH, next_xpath)
        wait = WebDriverWait(driver, 10)
        for answer in answers[index]:
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "problem-body")))
            time.sleep(0.5)
            if sub.text.count('已提交'):
                nxt.click()
                time.sleep(1)
                continue
            driver.find_element(By.XPATH, choices[answer]).click()
            if "is-disabled" not in sub.get_attribute("class"):
                # 提交按钮可用，点击提交
                sub.click()
                # 等待页面跳转到下一题
                time.sleep(2.5)
                # wait.until(EC.staleness_of(submit_button))
            else:
                # 提交按钮不可用，可能已经回答过，尝试点击“下一题”按钮
                next_button = driver.find_element(By.XPATH, next_xpath)
                if "is-disabled" not in next_button.get_attribute("class"):
                    next_button.click()
                    # 等待页面跳转到下一题
                    time.sleep(1)
                    # wait.until(EC.staleness_of(next_button))
                else:
                    # "下一题"按钮也不可点击，说明已经是最后一题，退出循环
                    print("已到最后一题")
                    break
    except Exception as e:
        print(e)


if __name__ == '__main__':
    print('等待登录...')
    driver = login()
    cookies = driver.get_cookies()
    cookie_dict = {}
    for cookie in cookies:
        key = cookie['name']
        value = cookie['value']
        cookie_dict[key] = value
    response = requests.get(url1, headers=header, cookies=cookie_dict)
    json_data = response.json()['data']

    filtered_data = {key: value for key, value in json_data['leaf_schedules'].items() if
                     isinstance(value, dict) and 'total' in value and 'done' in value}
    # print(len(filtered_data.items()))
    sorted_filtered_data = dict(sorted(filtered_data.items(), key=lambda item: int(item[0])))
    # 打印结果
    # print(len(sorted_filtered_data.items()))
    # print(sorted_filtered_data[0])
    for index, (key, value) in enumerate(sorted_filtered_data.items()):
        if value['total'] > value['done']:
            run(key, index, driver)
            time.sleep(4)
            # print(key, index)
    pass
    driver.quit()
