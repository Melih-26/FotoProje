import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk


class FotoUygulamasi:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Mini Foto Filtre")
        self.pencere.geometry("1000x700")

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

        self.foto_alani = tk.Label(pencere)
        self.foto_alani.pack(pady=10)

    def fotograf_ac(self):
        yol = filedialog.askopenfilename(
            filetypes=[("Görsel Dosyaları", "*.png *.jpg *.jpeg")]
        )

        if yol:
            self.orijinal = Image.open(yol).convert("RGB")
            self.foto = self.orijinal.copy()

            self.fotografi_goster()

    def fotografi_goster(self):
        if self.foto is None:
            return

        gosterilecek = self.foto.copy()
        gosterilecek.thumbnail((700, 450))

        self.foto_tk = ImageTk.PhotoImage(gosterilecek)
        self.foto_alani.config(image=self.foto_tk)


def calistir():
    pencere = tk.Tk()
    uygulama = FotoUygulamasi(pencere)
    pencere.mainloop()