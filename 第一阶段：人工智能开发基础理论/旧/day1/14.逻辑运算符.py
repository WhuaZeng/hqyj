"""
逻辑运算符 => 与或非
    与  and  并且的意思
    或   or  或者的意思
    非  not  非的意思
    注意: 他们得到的结果都是bool类型
语法:
    与 and
        True    and     True    ->  T
        True    and     False       F
        False   and     True        F
        False   and     False       F
    或 or
        True    or      True    ->  T
        True    or      False       T
        False   or      True        T
        False   or      False       F
    非 not
        not True    ->  F
        not False   ->  T
"""
print(10 > 9 and 10 < 11)   # T
print(10 < 9 and 10 < 11)   # F
print(10 > 9 and 10 < 9)    # F
print(10 < 9 and 20 < 19)   # F

print(10 > 9 or 10 < 11)    # T
print(10 > 9 or 10 < 9)     # T
print(9 > 10 or 10 < 11)    # T
print(9 < 8 or 10 < 5)      # F

print(not(10 > 9))          # F
print(not(10 < 9))          # T
