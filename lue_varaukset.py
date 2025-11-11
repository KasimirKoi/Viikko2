"""
Ohjelma joka lukee tiedostossa olevat varaustiedot
ja tulostaa ne konsoliin. Alla esimerkkitulostus:

Varausnumero: 123
Varaaja: Anna Virtanen
Päivämäärä: 31.10.2025
Aloitusaika: 10.00
Tuntimäärä: 2
Tuntihinta: 19.95 €
Kokonaishinta: 39.9 €
Maksettu: Kyllä
Kohde: Kokoustila A
Puhelin: 0401234567
Sähköposti: anna.virtanen@example.com

"""
from datetime import datetime
#Lisätään päivämäärän tarkistus
def main():
    # Määritellään tiedoston nimi suoraan koodissa
    varaukset = "varaukset.txt"

    # Avataan tiedosto ja luetaan sisältö
    with open(varaukset, "r", encoding="utf-8") as f:
        varaus = f.read().strip()

    # Tehdään silmukka joka käy läpi jokaisen varauksen
    for varaus in varaus.splitlines():
        varausTiedot = varaus.split('|')
    
    # Tulostetaan varaus konsoliin    
        print(f"Varausnumero: {varausTiedot[0]}")
        
        print(f"Varaaja: {varausTiedot[1]}")
        
        paivamaara = datetime.strptime(varaus.split('|')[2], "%Y-%m-%d").date()
        print("Päivämäärä:", paivamaara.strftime("%d.%m.%Y"))
        aloitusaika = datetime.strptime(varaus.split('|')[3], "%H:%M").time()
        
        print(f"Aloitusaika: {varausTiedot[3]}")
        
        print(f"Tuntimäärä: {varausTiedot[4]}")
        
        tuntimaara = int(varausTiedot[4])
        tuntihinta = float(varausTiedot[5])
        print(f"Tuntihinta: {varausTiedot[5]} €")
        
        print(f"Kokonaishinta: {tuntimaara * tuntihinta} €")
        
        maksettu = "Kyllä" if varausTiedot[6] in ["True"] else "Ei"
        print(f"Maksettu: {maksettu}")
    
        print(f"Kohde: {varausTiedot[7]}")
        
        print(f"Puhelin: {varausTiedot[8]}")
        
        print(f"Sähköposti: {varausTiedot[9]}")
        

if __name__ == "__main__":
    main()