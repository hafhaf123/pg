
class Auto:
    def __init__(self,SPZ,znacka,spotreba,kapacita,palivo,najeto):
        self.__SPZ = SPZ
        self.__znacka = znacka
        self.__spotreba = spotreba #na 100km
        self.__kapacita = kapacita #max paliva
        self.__palivo = palivo #kolik paliva je v nádrži
        self.__najeto = najeto 
        self.__garazovano = False

    def natankuj(self,litry):
        if litry < 0:
            raise ValueError("Nelze tankovat záporné množství paliva")
        if litry + self.__palivo >self.__kapacita:
            raise ValueError("Nelze tankovat více než je kapacita nádrže")
        
        self.__palivo += litry
        

    def dojezd(self):
        print(f"Dojezd: {self.__palivo / self.__spotreba * 100} km")
        return self.__palivo / self.__spotreba * 100
    
    def jed(self,kilometry):
        if kilometry < 0:
            raise ValueError("Nelze jet záporný počet kilometrů")
        if kilometry > self.dojezd():
            raise ValueError("Na tuto vzdálenost nemáte dostatek paliva")
        dojezd = self.dojezd()
        self.__najeto += kilometry
        self.__palivo -= kilometry * self.__spotreba / 100
        print(f"Najeto: {self.__najeto} km, Zbývající palivo: {self.__palivo} l")

    def __str__(self):
        return f"Auto: {self.__SPZ}, {self.__znacka}, Spotřeba: {self.__spotreba}l/100km, Kapacita: {self.__kapacita}l, Palivo: {self.__palivo}l, Najeto: {self.__najeto}km"

    def get_SPZ(self):
        return self.__SPZ

    def get_najeto(self):
        return self.__najeto

    def get_palivo(self):
        return self.__palivo

    def get_garazovano(self):
        return self.__garazovano

    def set_garazovano(self, garazovano):
        self.__garazovano = garazovano


class ElektoAuto(Auto):

class garaz:
    def __init__(self):
        self.__nazev = "nazev garáže"
        self.__auta = []
        

    def pridej_auto(self,auto):
        if auto not in self.__auta:
            self.__auta.append(auto)
        auto.set_garazovano(True)
        

    def najdi_auto(self,SPZ):
        for auto in self.__auta:
            if auto.get_SPZ() == SPZ:
                return auto
        return None

    def celkem_najeto(self):
        celkem = 0
        for auto in self.__auta:
            celkem += auto.get_najeto()

        print(f"Celkem najeto: {celkem} km")
        return celkem

    def potreba_tankovat(self,SPZ):
        auto = self.najdi_auto(SPZ)
        if  auto.get_palivo() == 0 and auto is not None:
            print(f"Auto {SPZ} potřebuje natankovat")
        else:
            print(f"Auto {SPZ} nepotřebuje natankovat nebo není v garáži")

    


if __name__ == "__main__":

    auto1 = Auto("1A2B3C","Škoda",6,50,20,10000)
    auto2 = Auto("4D5E6F","Ford",8,60,30,5000)
    auto3 = Auto("7G8H9I","Toyota",5,55,0,20000)
    print(auto1)
    auto1.natankuj(20)
    print(auto1)
    auto1.dojezd()
    auto1.jed(100)

    moje_garaz = garaz()
    print(f"{moje_garaz._garaz__nazev}")
    moje_garaz.pridej_auto(auto1)
    moje_garaz.pridej_auto(auto2)
    moje_garaz.pridej_auto(auto3)
    moje_garaz.potreba_tankovat("1A2B3C")
    moje_garaz.potreba_tankovat("4D5E6F")
    moje_garaz.potreba_tankovat("7G8H9I")
    if auto1.get_garazovano():
        print("Auto je garážované")
    else:
        print("Auto není garážované")
    moje_garaz.celkem_najeto()
    
    
