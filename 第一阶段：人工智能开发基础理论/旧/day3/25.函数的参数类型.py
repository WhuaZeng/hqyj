"""
函数的参数类型 => 了解
"""
# def add(a: int, b: int) -> int:
#     return a + b
# res = add(1, 2)
# print(res)

# def add(a:str,b:str) -> str:
#     return a + b
#
# # res = add('1','2')
# res = add(1,2)
# print(res,type(res))


def get_user_info(username:str,age:int) -> dict:
    return {"username":username,"age":age}

res = get_user_info("张三",18)
print(res)