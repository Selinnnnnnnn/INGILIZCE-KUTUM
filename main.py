import json
import random
from pathlib import Path
from shutil import copyfile
from string import punctuation
from tempfile import NamedTemporaryFile
from uuid import uuid4
from urllib.parse import urlsplit

KLASOR = Path(__file__).resolve().parent
DOGRU = "Doğru"
IPUCLU = "İpucuyla doğru"
YANLIS = "Yanlış"
BILMIYORUM = "Bilmiyorum"


BASLANGIC = {
    "borrow": ("ödünç almak", "Can I ___ your pen? I'll give it back after class."),
    "lend": ("ödünç vermek", "Could you ___ me your pen until tomorrow?"),
    "notice": ("farkına varmak; fark etmek", "Did you ___ the tiny crack in the glass?"),
    "avoid": ("kaçınmak", "We left early to ___ the rush-hour traffic."),
    "suggest": ("tavsiye etmek; önermek", "Which book would you ___ to a beginner?"),
    "improve": ("iyileştirmek", "Daily practice can ___ your pronunciation."),
    "accept": ("kabul etmek", "Will you ___ my invitation to dinner?"),
    "refuse": ("reddetmek", "You can politely ___ the offer if you don't want it."),
    "compare": ("karşılaştırmak", "Let's ___ the two prices to see which is lower."),
    "choose": ("seçmek", "You may ___ one dessert from the menu."),
    "forget": ("unutmak", "Write down the password so you don't ___ it."),
    "remember": ("hatırlamak; anımsamak", "Do you ___ where we first met?"),
    "translate": ("çevirmek; tercüme etmek", "Can you ___ this email from English into Turkish?"),
    "repair": ("tamir etmek; onarmak", "The mechanic will ___ the broken engine."),
    "measure": ("ölçmek", "Use a ruler to ___ the length of the line."),
    "weigh": ("tartmak", "Please ___ the parcel on the scales."),
    "pour": ("dökmek", "Please ___ the milk from the jug into my glass."),
    "stir": ("karıştırmak", "Use a spoon to ___ the soup in slow circles."),
    "freeze": ("donmak", "Water will ___ at zero degrees Celsius."),
    "melt": ("erimek", "The ice cubes will ___ in the hot sun."),
    "whisper": ("fısıldamak", "The baby is asleep, so please ___ instead of speaking loudly."),
    "shout": ("bağırmak", "The music was so loud I had to ___ to be heard."),
    "sew": ("dikmek", "Can you ___ this loose button back onto my coat?"),
    "swim": ("yüzmek", "Can you ___ from one side of the pool to the other?"),
    "climb": ("tırmanmak", "We used a ladder to ___ onto the roof."),
    "dig": ("kazmak", "Use this spade to ___ a hole for the tree."),
    "sweep": ("süpürmek", "Please use the broom to ___ the floor."),
    "fold": ("katlamak", "Please ___ the paper in half to make a card."),
    "peel": ("soymak", "Use a knife to ___ the orange before eating it."),
}


def harf_var(metin):
    for karakter in metin:
        if karakter.isalpha():
            return True
    return False


def kayitlari_ayikla(veri):
    if isinstance(veri, list):
        kelimeler = []
        for kelime in veri:
            if isinstance(kelime, str) and harf_var(kelime):
                kelimeler.append(kelime.strip().lower())
        return kelimeler
    kartlar = {}
    for kelime, alanlar in veri.items():
        kelime = kelime.strip().lower()
        if not harf_var(kelime) or kelime in kartlar:
            continue
        if not isinstance(alanlar, list) or len(alanlar) != 3:
            continue
        anlam, cumle, kaynak = alanlar
        if not isinstance(anlam, str) or not isinstance(cumle, str) or not isinstance(kaynak, str):
            continue
        if anlamlari_ayir(anlam):
            kartlar[kelime] = alanlar
    return kartlar


def oku(ad, varsayilan):
    yol = KLASOR / ad
    try:
        veri = json.loads(yol.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return varsayilan
    except ValueError:
        veri = None
    if isinstance(veri, type(varsayilan)):
        temiz = kayitlari_ayikla(veri)
        atlanan = len(veri) - len(temiz)
        if not atlanan:
            return temiz
        print(f"{ad}: {atlanan} geçersiz veya yinelenen kayıt atlandı.")
    else:
        temiz = varsayilan
    yedek = yol.with_name(f"{ad}.{uuid4().hex[:8]}.bak")
    copyfile(yol, yedek)
    kaydet(ad, temiz)
    print("Önceki dosya yedeklendi:", yedek.name)
    return temiz


def kaydet(ad, veri):
    with NamedTemporaryFile(dir=KLASOR, suffix=".tmp", delete=False) as dosya:
        gecici = Path(dosya.name)
    try:
        gecici.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")
        gecici.replace(KLASOR / ad)
    finally:
        gecici.unlink(missing_ok=True)


def baglanti_gecerli(baglanti):
    if len(baglanti.split()) != 1:
        return False
    try:
        adres = urlsplit(baglanti)
        return adres.scheme in ("http", "https") and bool(adres.hostname)
    except ValueError:
        return False


def kelime_ekle(kelimeler, kisisel_kelimeler):
    while True:
        kelime = input("İngilizce kelime (Enter: menü): ").strip().lower()
        if not kelime:
            return
        if harf_var(kelime) and kelime not in kelimeler:
            break
        print("En az bir harf içeren, sözlükte olmayan bir kelime gir.")
    while True:
        anlamlar = anlamlari_ayir(input("Türkçe karşılığı: "))
        if anlamlar:
            break
        print("En az bir harf içeren bir karşılık gir.")
    while True:
        kaynak = input("Sözlük maddesinin bağlantısı: ").strip()
        if baglanti_gecerli(kaynak):
            break
        print("Geçerli bir sözlük bağlantısı gir.")
    while True:
        cumle = input("Bir ___ içeren İngilizce cümle (atlamak için Enter): ").strip()
        if not cumle or (cumle.count("___") == 1 and "____" not in cumle):
            break
        print("Kelimenin yerine tam bir kez üç alt çizgi (___) yaz.")
    kisisel_kelimeler[kelime] = ["; ".join(anlamlar), cumle, kaynak]
    kaydet("kelimelerim.json", kisisel_kelimeler)
    print("Kelime eklendi.")


def sozlugu_hazirla(indirilen_kelimeler, kisisel_kelimeler):
    baslangic = {}
    for kelime, (anlam, cumle) in BASLANGIC.items():
        adres = "https://en.wiktionary.org/wiki/" + kelime
        baslangic[kelime] = [anlam, cumle, adres]

    kelimeler = {}
    for kaynak in (indirilen_kelimeler, baslangic, kisisel_kelimeler):
        for kelime, (metin, cumle, adres) in kaynak.items():
            anlamlar = anlamlari_ayir(metin)
            if not anlamlar:
                continue
            karsiliklar = set(anlamlar)
            if kelime in kelimeler:
                karsiliklar.update(kelimeler[kelime]['karsiliklar'])
            kelimeler[kelime] = {
                "anlam": anlamlar[0],
                "cumle": cumle,
                "kaynak": adres,
                "karsiliklar": karsiliklar,
            }
    return kelimeler


def anlamlari_ayir(metin):
    anlamlar = []
    metin = metin.replace(",", ";").replace("/", ";")
    for parca in metin.split(";"):
        anlam = cevabi_duzenle(parca)
        if harf_var(anlam):
            anlamlar.append(anlam)
    return anlamlar


def cevabi_duzenle(metin):
    metin = metin.rstrip(punctuation + " …’”»\t\n\r")
    metin = metin.replace("I", "ı").replace("İ", "i")
    kelimeler = metin.lower().split()
    return " ".join(kelimeler)


def ortak_anlam_var(anlamlar, diger_anlamlar):
    for anlam in anlamlar:
        if anlam in diger_anlamlar:
            return True
    return False


def secenekleri_hazirla(kelime, dogru, mod, kelimeler):
    hedef_anlamlar = kelimeler[kelime]["karsiliklar"]
    yanlis_secenekler = set()
    for aday_kelime, kart in kelimeler.items():
        if ortak_anlam_var(hedef_anlamlar, kart["karsiliklar"]):
            continue
        if mod == "1":
            yanlis_secenekler.add(kart["anlam"])
        else:
            yanlis_secenekler.add(aday_kelime)
    if len(yanlis_secenekler) < 3:
        return {}
    liste = random.sample(sorted(yanlis_secenekler), 3)
    liste.append(dogru)
    random.shuffle(liste)
    siklar = {}
    for i, harf in enumerate("ABCD"):
        siklar[harf] = liste[i]
    return siklar


def cevap_al(dogru, karsiliklar, siklar):
    for harf, secenek in siklar.items():
        print(f"{harf}) {secenek}")
    ipucu = False
    while True:
        cevap = input("Cevabın (? ipucu, 0 bilmiyorum, /menü dön): ").strip()
        if cevap.lower() == "/menü":
            return "menü"
        if cevap == "0":
            return BILMIYORUM
        if cevap == "?":
            print(f"İpucu: {dogru[0]}… ({len(dogru)} karakter)")
            ipucu = True
            continue
        if siklar:
            harf = cevap.upper()
            if harf not in siklar:
                print("A, B, C veya D gir.")
                continue
            bildi = siklar[harf] == dogru
        else:
            if not cevap:
                print("Bir karşılık yaz veya geçmek için 0 gir.")
                continue
            bildi = cevabi_duzenle(cevap) in karsiliklar
        if not bildi:
            return YANLIS
        if ipucu:
            return IPUCLU
        return DOGRU


def soru_sor(kelime, mod, kelimeler):
    kart = kelimeler[kelime]
    anlam = kart["anlam"]
    dogru = anlam
    soru = f"{kelime} Türkçede ne demek?"
    if mod == "2":
        dogru = kelime
        soru = f"“{anlam}” hangi İngilizce kelime?"
    elif mod == "3":
        dogru = kelime
        soru = f"{kart['cumle']} (Hedef anlam: {anlam})"
    print("\n" + soru)
    siklar = {}
    if mod != "6":
        siklar = secenekleri_hazirla(kelime, dogru, mod, kelimeler)
        if not siklar:
            print("Yeterli farklı seçenek yok. Bu soru atlandı.")
            return None
    sonuc = cevap_al(dogru, kart["karsiliklar"], siklar)
    if sonuc != "menü":
        print(f"{sonuc}. {kelime} = {anlam}")
        print("Kaynak:", kart["kaynak"])
    return sonuc


def tur_oyna(mod, kelimeler, tekrar_kutusu):
    sorular = list(kelimeler)
    if mod == "4":
        sorular = list(tekrar_kutusu)
        mod = "1"
    elif mod == "3":
        sorular = []
        for kelime, kart in kelimeler.items():
            if kart["cumle"]:
                sorular.append(kelime)
    if not sorular:
        print("Bu turda çalışılacak kelime yok.")
        return

    sayac = {DOGRU: 0, IPUCLU: 0, YANLIS: 0, BILMIYORUM: 0}
    soru_sayisi = min(10, len(sorular))
    secilen_kelimeler = random.sample(sorular, soru_sayisi)
    for kelime in secilen_kelimeler:
        sonuc = soru_sor(kelime, mod, kelimeler)
        if sonuc == "menü":
            break
        if sonuc is None:
            continue
        sayac[sonuc] += 1
        if sonuc == DOGRU and kelime in tekrar_kutusu:
            tekrar_kutusu.remove(kelime)
        elif sonuc != DOGRU and kelime not in tekrar_kutusu:
            tekrar_kutusu.append(kelime)
        kaydet("yanlislar.json", tekrar_kutusu)
    print(f"Tur sonucu ({sum(sayac.values())} soru)")
    for sonuc, adet in sayac.items():
        print(f"{sonuc}: {adet}")


MENU = """
1. İngilizce → Türkçe
2. Türkçe → İngilizce
3. Cümlede bul
4. Tekrar kutum ({adet} kelime)
5. Kelime ekle
6. Yazarak hatırla
0. Çıkış"""


def main():
    print("İngilizce Kutum")
    kisisel_kelimeler = oku("kelimelerim.json", {})
    indirilen_kelimeler = oku("vikisozluk.json", {})
    kelimeler = sozlugu_hazirla(indirilen_kelimeler, kisisel_kelimeler)
    tekrar_kutusu = []
    for kelime in oku("yanlislar.json", []):
        if kelime in kelimeler and kelime not in tekrar_kutusu:
            tekrar_kutusu.append(kelime)
    while True:
        print(MENU.format(adet=len(tekrar_kutusu)))
        mod = input("Seçimin: ").strip()
        if mod == "0":
            return
        if mod in ("1", "2", "3", "4", "6"):
            tur_oyna(mod, kelimeler, tekrar_kutusu)
        elif mod == "5":
            kelime_ekle(kelimeler, kisisel_kelimeler)
            kelimeler = sozlugu_hazirla(indirilen_kelimeler, kisisel_kelimeler)
        else:
            print("Menüden 0 ile 6 arasında bir numara seç.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nÇıkış.")
    except OSError as hata:
        print("Dosya işlemi tamamlanamadı:", hata)
