import numpy as np
from PIL import Image, ImageFilter, ImageDraw

def yukle(yol: str) -> np.ndarray:
    """Fotoğrafı açar, RGB formatına dönüştürür ve NumPy dizisi olarak döndürür."""
    return np.array(Image.open(yol).convert("RGB"))


def kaydet(d: np.ndarray, yol: str) -> None:
    """NumPy dizisini fotoğraf dosyası olarak kaydeder."""
    Image.fromarray(d.astype(np.uint8)).save(yol)

    def gri(d: np.ndarray) -> np.ndarray:
        """Fotoğrafı gri tonlamaya dönüştürür."""

    g = 0.299 * d[:, :, 0] + 0.587 * d[:, :, 1] + 0.114 * d[:, :, 2]

    g = g.astype(np.uint8)

    return np.stack([g, g, g], axis=2)

def parlaklik(d: np.ndarray, miktar: int) -> np.ndarray:
    """Fotoğrafın parlaklığını artırır veya azaltır."""

    sonuc = d.astype(np.int16) + miktar

    return np.clip(sonuc, 0, 255).astype(np.uint8)

def gri(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı gri tonlamaya dönüştürür."""

    g = 0.299 * d[:, :, 0] + 0.587 * d[:, :, 1] + 0.114 * d[:, :, 2]

    g = g.astype(np.uint8)

    return np.stack([g, g, g], axis=2)

def negatif(d: np.ndarray) -> np.ndarray:
    """Fotoğrafın renklerini tersine çevirir."""

    return (255 - d).astype(np.uint8)

def esik(d: np.ndarray, t: int = 128) -> np.ndarray:
    """Fotoğrafı siyah-beyaz görüntüye dönüştürür."""

    g = gri(d)[:, :, 0]

    bw = np.where(g >= t, 255, 0).astype(np.uint8)

    return np.stack([bw, bw, bw], axis=2)

def sepya(d: np.ndarray) -> np.ndarray:
    """Fotoğrafa eski fotoğraf görünümü kazandırır."""

    r, g, b = d[:, :, 0], d[:, :, 1], d[:, :, 2]

    yr = 0.393 * r + 0.769 * g + 0.189 * b
    yg = 0.349 * r + 0.686 * g + 0.168 * b
    yb = 0.272 * r + 0.534 * g + 0.131 * b

    out = np.stack([yr, yg, yb], axis=2)

    return np.clip(out, 0, 255).astype(np.uint8)

def bulanik(d: np.ndarray, yaricap: float = 3) -> np.ndarray:
    """Fotoğrafı bulanıklaştırır."""

    im = Image.fromarray(d).filter(ImageFilter.GaussianBlur(yaricap))

    return np.array(im)

def kenar(d: np.ndarray) -> np.ndarray:
    """Fotoğraftaki kenarları algılar."""

    im = Image.fromarray(d).convert("L").filter(ImageFilter.FIND_EDGES)

    k = np.array(im).astype(np.uint8)

    return np.stack([k, k, k], axis=2)

def damga(d: np.ndarray, metin: str = "© Foto Filtre") -> np.ndarray:
    """Fotoğrafın üzerine yarı saydam yazı damgası ekler."""

    im = Image.fromarray(d).convert("RGBA")

    katman = Image.new("RGBA", im.size, (0, 0, 0, 0))

    ciz = ImageDraw.Draw(katman)

    genislik, yukseklik = im.size

    ciz.rectangle(
        (0, yukseklik - 40, genislik, yukseklik),
        fill=(0, 0, 0, 110)
    )

    ciz.text(
        (10, yukseklik - 30),
        metin,
        fill=(255, 255, 255, 235)
    )

    return np.array(Image.alpha_composite(im, katman).convert("RGB"))

def dondur(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı 90 derece saat yönünde döndürür."""

    return np.rot90(d, k=-1).copy()

def aynala(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı yatay olarak aynalar."""

    return np.fliplr(d).copy()

def keskinlestir(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı keskinleştirir."""

    im = Image.fromarray(d).filter(ImageFilter.SHARPEN)

    return np.array(im)