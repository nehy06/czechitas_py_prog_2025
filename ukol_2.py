import requests
import json

# === Definice funkcí ===
# === def funkce na hledání IČO ===
def hledame_ico(ico):  
    # pospojování adresy, ze které IČO tahám + vstupu
    adresa_plus_ico = 'https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/' + ico
    # poslání requestu + uložení do proměnné
    response = requests.get(adresa_plus_ico)
    # převod na json
    vypis = response.json()
    
    # výpis názvu subjektu + adresu sídla
    print(vypis['obchodniJmeno'])
    # adresa je v key - sidlo + vnořený dict. s key "textovaAdresa"
    print(vypis['sidlo']['textovaAdresa'])


# -------------------------------------------------------------------------------------------------------


# === def funkce na hledání podle jména ===
def hledame_detaily_dle_nazvu(nazev_firmy):
    # vyhledá subjekty podle názvu firmy a vrátí je

    # slovník s headers - je to parametr metody post
    headers = {
        "accept": "application/json",
        "Content-Type": "application/json",
    }

    # co hledám za firmu - její název - převod do JSON formátu
    data_subjekt = json.dumps({"obchodniJmeno": nazev_firmy})

    # poslání requestu + uložení do proměnné
    response_seznam_subjektu = requests.post('https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat', headers = headers, data = data_subjekt)

    # převod odpovědi na JSON
    subjekty = response_seznam_subjektu.json()

    # vrácení dat o subjektech
    return subjekty

# === def funkce pro získání číselníku právních forem ===
def volani_ciselniku():
    # stáhne číselník právních forem z API a vrátí položky

    # slovník s headers - je to parametr metody post
    headers = {
        "accept": "application/json",
        "Content-Type": "application/json",
    }

    # data pro požadavek na číselník - převod do JSON formátu
    data_ciselnik = json.dumps({
        "kodCiselniku": "PravniForma",
        "zdrojCiselniku": "res"
    })

    # request na číselník
    response_ciselnik_firem = requests.post('https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ciselniky-nazevniky/vyhledat', headers = headers, data = data_ciselnik)

    # převod odpovědi na JSON
    ciselnik = response_ciselnik_firem.json()

    # vytažení položek číselníku z odpovědi
    polozky = ciselnik['ciselniky'][0]['polozkyCiselniku']

    # vrácení položek
    return polozky

# === def funkce pro nalezení právní formy podle kódu ===
def hledame_pravni_formu(polozky, hledany_kod):
    # prohledá položky číselníku a hledá shodu s kódem
    for polozka in polozky:
        if polozka["kod"] == hledany_kod:
            return polozka["nazev"][0]["nazev"]
    # pokud kód nenajde, vrátí náhradní text
    return "Neznámá právní forma"

# === def funkce pro finální výpisy ===
def zobrazeni_vysledku(subjekty, polozky):
    # vypíše výsledky hledání - název firmy, IČO a právní formu

    # výpis počtu nalezených subjektů
    print(f'Nalezeno subjektů: {subjekty["pocetCelkem"]}')

    # projde všechny nalezené subjekty a vypíše jejich údaje
    for subjekt in subjekty['ekonomickeSubjekty']:
        jmeno = subjekt['obchodniJmeno']
        ico = subjekt['ico']

        # vytažení kódu právní formy ze subjektu
        kod_pravni_formy = subjekt['pravniForma']

        # najde název právní formy podle kódu
        pravni_forma = hledame_pravni_formu(polozky, kod_pravni_formy)

        # vypíše název, IČO a právní formu
        print(f'{jmeno}, {ico}, {pravni_forma}')

  
# -------------------------------------------------------------------------------------------------------
# === MAIN ===


ico_or_name = input('Znáte IČO firmy nebo její název? (1 = IČO, 2 = název firmy): ')
if ico_or_name == "1":
    # testovací ičo
    ico = str(22834958)
    # pokud chci input uživatele, použiju řádek níže. 
    # ico = input('Zadejte IČO firmy: ')
    hledame_ico(ico = ico)
    
else:
    nazev_firmy = "moneta"
    # pokud chci input uživatele, použiju řádek níže.
    # nazev_firmy = input('Zadejte název subjektu, který hledáte: ')

    # získání subjektů z API
    subjekty = hledame_detaily_dle_nazvu(nazev_firmy)
    # získání číselníku právních forem z API
    polozky = volani_ciselniku()
    # zobrazení výsledků
    zobrazeni_vysledku(subjekty, polozky)