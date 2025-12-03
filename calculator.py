class calculator:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        return a/b
cal=calculator()
print("Add=",cal.add(5,1))
print("Sub=",cal.sub(5,2))
print("Mul=",cal.mul(5,3))
print("Div=",cal.div(10,5))