"""
将数据写入到JSON文件当中
    1. 导包 => import json
    2. with open('JSON数据文件名','参数',encoding='utf-8') as f
    3. json.dump(字典,参数,ensure_ascii=False)
        解释 =>
            with => 固定语法
            open => 打开JSON数据,打开文件(JSON数据文件名)
            参数 =>
                w   => wirte => 写入文件
                r   => read  => 读取文件
                b   => binary => 二进制
            encoding='utf-8' => 通用编码格式 utf-8 全球通用编码格式
            as => 取个小名
                比如: 爱新觉罗 * 溥仪   as  溥仪
            encoding='utf-8' => 解决中文乱码的
注意: 数据操作有s的,文件操作是没有s的
"""
import json
data_dict = {
    "username":"张三",
    "age":18,
    "gender":"男"
}
# 写入文件
with open('dict.json','w',encoding='utf-8') as f:
    # 将数据 data_dict 写入到 dict 文件里面来
    json.dump(data_dict,f,ensure_ascii=False)