class USA():
    def capital(self):
        print("Washington, D.C.")
    def countrydevelopment(self):
        print("USA is a developed country")
class India():
    def capital(self):
        print("New Delhi")
    def countrydevelopment(self):
        print("India is a developing country")
class japan():
    def capital(self):
        print("Tokyo")
    def countrydevelopment(self):
        print("Japan is a developed country")

objusa=USA()
objindia=India()
objjapan=japan()

for c in (objusa, objindia, objjapan):
    c.capital()
    c.countrydevelopment()
