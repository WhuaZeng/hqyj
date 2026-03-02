"""
子类可以继承多个父类里面的内容
"""
class F:
    def 严谨(self):
        pass
    def 赚钱(self):
        pass
class M:
    def 有爱(self):
        pass

class S(F,M):# 继承多个
    def 花钱(self):
        pass
s = S()
s.花钱()
s.有爱()
s.赚钱()
s.严谨()