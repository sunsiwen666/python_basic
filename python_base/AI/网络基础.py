'''
    网络基础知识 - ip
    ip地址：
        可以理解为就是设备在互联网中的地址（唯一身份证），每个连接网络的设备都有自己的ip地址，用来定位设备在互联网
        中的位置
    ipv4 地址：32位
    ipv6 地址：128位

    127.0.0.1：本地回环地址，指向本机

    域名：
        可以理解为就是设备在互联网中的名称，用来定位设备在互联网中的位置
        通过DNS(域名解析服务器)解析，将域名转换为ip地址，实现设备的定位
        例如：www.baidu.com
        例如：www.taobao.com

    端口：
        用来标识计算机设备中的运行中的程序
        https: 443 默认端口号
        http: 80    默认端口号


    网络模型：
        OSI网络模型:
            7层模型
            应用层：负责处理用户请求，提供网络服务
            表示层：负责将数据转换为可读的格式，例如：将文本转换为二进制数据
            会话层：负责建立、维护和终止会话，例如：建立http会话
            传输层：负责将数据从源设备传输到目标设备，例如：将http请求发送到服务器
            网络层：负责将数据从源设备传输到目标设备，例如：将http请求发送到服务器
            数据链路层：负责将数据从源设备传输到目标设备，例如：将http请求发送到服务器
            物理层：负责将数据从源设备传输到目标设备，例如：将http请求发送到服务器
        TCP/IP网络模型:
            4层模型
            应用层：负责处理用户请求，提供网络服务
            传输层：负责将数据从源设备传输到目标设备，例如：将http请求发送到服务器
            网络层：负责将数据从源设备传输到目标设备，例如：将http请求发送到服务器
            网络接口层：负责将数据从源设备传输到目标设备，例如：将http请求发送到服务器

    http协议：
        超文本传输协议，用来在互联网上传输数据
        特点：
            基于文本的协议：请求和响应的部分的协议内容为文本格式，底层通过TCP协议传输，稳定性强
            基于请求-响应模型：一次请求对应一次响应，必须由客户端发起请求，服务器才能响应请求
            无状态协议：每次请求都是独立的，服务器不会记住之前的请求，只能根据当前请求进行响应
        请求格式：
            请求行：请求方法 空格 资源路径 空格 协议版本
            请求头：请求头字段：请求头值
            空行：
            请求体：请求体内容

        响应格式：
            状态码：200 成功 400 请求参数错误 405 方法不允许 404 资源不存在 500 服务器错误
            响应行：状态码 空格 状态描述 空格 协议版本 
            响应头：响应头字段：响应头值
            空行：
            响应体：响应体内容


    http 和 https 的区别：
        http：超文本传输协议，不提供加密传输，数据在传输过程中容易被截获
        https：超文本传输安全协议，提供加密传输，数据在传输过程中被加密，安全
        例如：https://www.baidu.com
'''


'''
    PyPI: 是由Python官方和社区共同维护的Python软件仓库，用来存储和分享Python软件包
    pip: pip是Python官方提供的python包管理工具，提供了Python包的查找、下载、安装、卸载等功能
'''

# 使用python代码调用deepseek大模型

# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

# 配置OpenAI SDK
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")

# 与ai大模型进行交互
response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "你是谁"},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}}
)

print(response.choices[0].message.content)