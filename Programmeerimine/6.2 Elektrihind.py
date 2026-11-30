from decimal import Decimal

def elektrihind(senti_kWh: float) -> float:
    return float(Decimal(senti_kWh) * Decimal('10'))



hind_senti = float(input("Sisesta elektrihind sentides kilovatt-tunni kohta: "))
hind_euro_MWh = elektrihind(hind_senti)
print(f"{hind_euro_MWh:.13f}")