import tkinter as tk
import numpy as np
from tkinter import filedialog
from PIL import Image, ImageTk
from src.core import islemler as F



class FotoUygulamasi:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Mini Foto Filtre")
        self.pencere.geometry("1100x900")

        self.orijinal = None
        self.foto = None
        self.foto_tk = None

        self.baslik = tk.Label(
            pencere,
            text="Mini Foto Filtre",
            font=("Arial", 20, "bold")
        )
        self.baslik.pack(pady=10)

        self.ac_butonu = tk.Button(
            pencere,
            text="Fotoğraf Aç",
            command=self.fotograf_ac
        )
        self.ac_butonu.pack(pady=10)

        self.sifirla_butonu = tk.Button(
            pencere,
            text="Orijinale Dön",
            command=self.orijinale_don
        )
        self.sifirla_butonu.pack(pady=5)  

        self.kaydet_butonu = tk.Button(
            pencere,
            text="Fotoğraf Kaydet",
            command=self.fotograf_kaydet
        )
        self.kaydet_butonu.pack(pady=5)              

        self.gri_butonu = tk.Button(
            pencere,
            text="Gri Tonlama",
            command=self.gri_uygula
)
        self.gri_butonu.pack(pady=5)

        self.negatif_butonu = tk.Button(
            pencere,
            text="Negatif",
            command=self.negatif_uygula
        )
        self.negatif_butonu.pack(pady=5)   
        
        self.sepya_butonu = tk.Button(
            pencere,
            text="Sepya",
            command=self.sepya_uygula
        )
        self.sepya_butonu.pack(pady=5)     

        self.parlaklik_butonu = tk.Button(
            pencere,
            text="Parlaklık +40",
            command=self.parlaklik_uygula
        )
        self.parlaklik_butonu.pack(pady=5)                

        self.foto_alani = tk.Label(pencere)
        self.foto_alani.pack(pady=10)

        self.esik_butonu = tk.Button(
            pencere,
            text="Eşikleme",
            command=self.esik_uygula
        )
        self.esik_butonu.pack(pady=5)     

        self.bulanik_butonu = tk.Button(
            pencere,
            text="Bulanıklaştır",
            command=self.bulanik_uygula
        )
        self.bulanik_butonu.pack(pady=5)   

        self.kenar_butonu = tk.Button(
            pencere,
            text="Kenar Algılama",
            command=self.kenar_uygula
        )
        self.kenar_butonu.pack(pady=5)     

        self.damga_butonu = tk.Button(
            pencere,
            text="Filigran Ekle",
            command=self.damga_uygula
        )
        self.damga_butonu.pack(pady=5)  

        self.dondur_butonu = tk.Button(
            pencere,
            text="90° Döndür",
            command=self.dondur_uygula
        )
        self.dondur_butonu.pack(pady=5)   

        self.aynala_butonu = tk.Button(
            pencere,
            text="Yatay Aynala",
            command=self.aynala_uygula
        )
        self.aynala_butonu.pack(pady=5)  

        self.keskinlestir_butonu = tk.Button(
            pencere,
            text="Keskinleştir",
            command=self.keskinlestir_uygula
        )
        self.keskinlestir_butonu.pack(pady=5)                                    

    def fotograf_ac(self):
        yol = filedialog.askopenfilename(
            filetypes=[("Görsel Dosyaları", "*.png *.jpg *.jpeg")]
        )

        if yol:
            self.orijinal = Image.open(yol).convert("RGB")
            self.foto = self.orijinal.copy()

            self.fotografi_goster()

    def fotograf_kaydet(self):
        if self.foto is None:
            return

        yol = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG Dosyası", "*.png"),
                ("JPEG Dosyası", "*.jpg")
            ]
        )

        if yol:
            self.foto.save(yol)            

    def orijinale_don(self):
        if self.orijinal is None:
            return

        self.foto = self.orijinal.copy()
        self.fotografi_goster()            

    def gri_uygula(self):
        if self.foto is None:
            return

        dizi = F.gri(__import__("numpy").array(self.foto))
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()

    def negatif_uygula(self):
        if self.foto is None:
            return

        dizi = F.negatif(np.array(self.foto))
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()

    def sepya_uygula(self):
        if self.foto is None:
            return

        dizi = F.sepya(np.array(self.foto))
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()    

    def parlaklik_uygula(self):
        if self.foto is None:
            return

        dizi = F.parlaklik(np.array(self.foto), 40)
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()       

    def esik_uygula(self):
        if self.foto is None:
            return

        dizi = F.esik(np.array(self.foto))
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()     

    def bulanik_uygula(self):
        if self.foto is None:
            return

        dizi = F.bulanik(np.array(self.foto), 3)
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()      

    def kenar_uygula(self):
        if self.foto is None:
            return

        dizi = F.kenar(np.array(self.foto))
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()   
        
    def damga_uygula(self):
        if self.foto is None:
            return

        dizi = F.damga(np.array(self.foto), "© Melih")
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()   
        
    def dondur_uygula(self):
        if self.foto is None:
            return

        dizi = F.dondur(np.array(self.foto))
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()    

    def aynala_uygula(self):
        if self.foto is None:
            return

        dizi = F.aynala(np.array(self.foto))
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()   

    def keskinlestir_uygula(self):
        if self.foto is None:
            return

        dizi = F.keskinlestir(np.array(self.foto))
        self.foto = Image.fromarray(dizi)
        self.fotografi_goster()                             
                
    def fotografi_goster(self):
        if self.foto is None:
            return

        gosterilecek = self.foto.copy()
        gosterilecek.thumbnail((650, 400))

        self.foto_tk = ImageTk.PhotoImage(gosterilecek)
        self.foto_alani.config(image=self.foto_tk)


def calistir():
    pencere = tk.Tk()
    uygulama = FotoUygulamasi(pencere)
    pencere.mainloop()