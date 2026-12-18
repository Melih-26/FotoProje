from pathlib import Path
from src.core import islemler as F

giris = "ornek/manzara.png"
cikti = Path("cikti")
cikti.mkdir(exist_ok=True)

orijinal = F.yukle(giris)

print("Orijinal fotoğraf:", orijinal.shape)

testler = {
    "gri": F.gri(orijinal),
    "parlaklik": F.parlaklik(orijinal, 40),
    "negatif": F.negatif(orijinal),
    "esik": F.esik(orijinal),
    "sepya": F.sepya(orijinal),
    "bulanik": F.bulanik(orijinal),
    "kenar": F.kenar(orijinal),
    "damga": F.damga(orijinal, "© Melih"),
    "dondur": F.dondur(orijinal),
    "aynala": F.aynala(orijinal),
    "keskinlestir": F.keskinlestir(orijinal),
}

for ad, sonuc in testler.items():
    F.kaydet(sonuc, str(cikti / f"{ad}.png"))
    print(f"{ad}: BASARILI - {sonuc.shape}")

print("Tum filtreler test edildi.")