class temp:
    def __init__(self,c):
        self.c=c
        self.f=""
        self.k=""
    def con1(self):
        print("celcius:",self.c)
        self.f=((9/5)*self.c)+32
        print("fahrerheit:",self.f)
    def con2(self):
        self.k=self.c+273.15
        print("kelvin:",self.k)
t=temp(35)
t.con1()
t.con2()

