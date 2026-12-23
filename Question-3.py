class calc:
    def setvalues(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        print("Result: ",self.a+self.b)
    def mul(self):
        print("Result: ",self.a*self.b)
        
a=int(input())
b=int(input())
c=calc()
c.setvalues(a,b)

while True:
    ch=int(input())
    if ch==1:
        c.add()
    elif ch==2:
        c.mul()
    elif ch==0:
        print("Exiting!")
        break
    else:
        print("invalid choice")
