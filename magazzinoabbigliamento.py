#FUNZIONI
def calcola_somma(lista_prezzi):
    return sum(lista_prezzi)

def applica_sconto(valore, percentuale):
    sconto = (valore * percentuale) / 100
    return valore - sconto 

def agg_iva (valore, aliquota_iva):
    importo_iva = (valore * aliquota_iva) / 100
    return valore + importo_iva


#DEFINIZIONE MAGAZZINO (ABBIGLIAMENTO)
magazzino = {
    "A1": {"nome": "maglietta", "prezzo": 15.00},
    "A2": {"nome": "jeans", "prezzo": 40.00},
    "A3": {"nome": "felpa", "prezzo": 35.00},
    "A4": {"nome": "giubbotto", "prezzo": 80.00},
    "A5": {"nome": "calze", "prezzo": 4.50},
    "A6": {"nome": "scarpe", "prezzo": 70.00}
}

#LOGICA DI ACQUISTO (CARRELLO)
prezzi_carrello = []
print("--- Benvenuto nel magazzino ---")
print("--- Prodotti disponibili ---")
for codice, info in magazzino.items():
    print(f"Codice [{codice}] --> {info['nome'].capitalize()}:{info['prezzo']:.2f}€")
print("-"*45)
print("Digita il codice del prodotto per aggiungerlo al carrello.")
print("Scrivi 'fine' per andare alla cassa\n")

while True:
    scelta = input("Inserisci il codice del prodotto ").strip()
    
    if scelta.lower() == 'fine':
        break
    
    if scelta in magazzino:
        # Recuperiamo il nome e il prezzo usando il codice inserito
        prodotto_scelto = magazzino[scelta]
        nome = prodotto_scelto["nome"]
        prezzo_prodotto = prodotto_scelto["prezzo"]
        
        prezzi_carrello.append(prezzo_prodotto)
        print(f"--> {nome.capitalize()} aggiunto al carrello ({prezzo_prodotto:.2f}€).")
    else:
        print("Codice non valido! Inserisci un numero del catalogo.")


if len(prezzi_carrello)>0:
    somma_totale = calcola_somma(prezzi_carrello)
    print(f"\nHai nel carrello {len(prezzi_carrello)} prodotti, per un totale di €: {somma_totale:.2f}")
    
    perc_sconto = float(input("Inserisci la percentuale di sconto da applicare: "))
    totale_scontato = applica_sconto(somma_totale, perc_sconto)
    
    perc_iva = float(input("Inserisci la percentuale IVA da applicare: "))
    prezzo_finale_ivato = agg_iva(totale_scontato, perc_iva)
    valore_iva_euro = (totale_scontato * perc_iva) / 100
else:
    print("\nCarrello vuoto. Nessun scontrino emesso.")



print("-" * 34)
print("            SCONTRINO            ")
print("-" * 34)
print(f"{'Prezzo scontato:':<20} € {totale_scontato:>8.2f}")
print(f"{f'IVA ({perc_iva:.0f}%):':<20} € {valore_iva_euro:>8.2f}")
print("-" * 34)
print(f"{'TOTALE DA PAGARE:':<20} € {prezzo_finale_ivato:>8.2f}")
print("-" * 34)

input("\nPremi INVIO per uscire dal programma...")

    


