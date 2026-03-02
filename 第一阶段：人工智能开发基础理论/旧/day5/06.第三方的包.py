"""
就是第三方机构或者三方大牛写的包 =>
需要进行下载 => 可以使用清华源
    -i https://mirrors.tuna.tsinghua.edu.cn/pypi/web/simple
    清华源
1. 下载第三方的包 => pip install emoji -i https://mirrors.tuna.tsinghua.edu.cn/pypi/web/simple
    -i => 临时切换镜像文件
2. 导入   => import emoji
3. 使用
"""
# 利用第三方的包做了一个emoji
import emoji
print(emoji.emojize(":red_heart:"))
