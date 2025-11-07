import math

class Locality:
    def __init__(self,name, locality_coefficient):
        self.name = name
        self.locality_coefficient = locality_coefficient
        
class Property:
    def __init__(self, locality):
        self.locality = locality
        
class Estate(Property):
    # třída je potomkem třídy Property
    def __init__(self, locality: Locality, estate_type: str, area: float):
        super().__init__(locality)  # děděný atribut z Property
        self.estate_type = estate_type # typ nemovitosti
        self.area = area # velikost nemovitosti
    
    #just for funzies
    def __str__(self):
        return (f"Informace o nemovitosti:\n"
                f"Lokalita:{self.locality}\n"
                f"Typ nemovitosti:{self.estate_type}\n"
                f"Velikost pozemku:{self.area}")
    
    # funkce pro výpočet daně za pozememk
    def calculate_tax(self) -> int:
        # ověření, o jaký typ pozemku se jedná
        # určení koeficientu pro výpočet
        if self.estate_type == "land":
            tax_coef = 0.85
        elif self.estate_type == "building site":
            tax_coef = 9
        elif self.estate_type == "forrest":
            tax_coef = 0.35
        elif self.estate_type == "garden":
            tax_coef = 2
            
        # výpočet daně z pozemku - zaokrouhlená
        tax = int(math.ceil(tax_coef * self.area * self.locality.locality_coefficient))
        return tax
 
class Residence(Property):
    def __init__(self, locality: Locality, area:float, commercial: bool = False):
        super().__init__(locality)
        self.area = area
        self.commercial = commercial # zda je nemovitost komerčního typu nebo ne - ovlivňuje výpočet daně
        
    def __str__(self):
        return (f"Informace o nemovitosti:\n"
                f"Lokalita: {self.locality.name}\n"
                f"Koeficient lokality: {self.locality.locality_coefficient}\n"
                f"Plocha: {self.area} m²\n"
                f"Komerční: {self.commercial}")
    
    def calculate_tax(self) -> float:
        tax = self.area * self.locality.locality_coefficient * 15
        
        if self.commercial == True:
            tax *= 2
        
        return tax

            
# definice jednotlivých instancí lokalit
manetin = Locality("Manětín", 0.8)
brno = Locality("Brno", 3)
        
# jednotlivé nemovitosti
zemedelsky_pozemek = Estate(area = 900, locality = manetin, estate_type = "land")
dum = Residence(area = 120, locality = manetin)
kancelar = Residence(area = 90, locality = brno, commercial = True)

print(zemedelsky_pozemek.calculate_tax())
print(dum.calculate_tax())
print(kancelar.calculate_tax())