import csv # Dosya işlemleri için kütüphane ekliyoruz 

# Malzeme bilgilerini tutacak bir sınıf tanımlıyoruz 
class Malzeme:
    def __init__(self, ad, tur, p, s, e, t):
        self.ad = ad # Malzeme ismi
        self.tur = tur # Malzeme türü (Metal, Seramik vb.)
        self.p = p # Yoğunluk değeri
        self.s = s # Mukavemet değeri
        self.e = e # Esneklik değeri
        self.t = t # Sıcaklık değeri

    # Malzeme bilgilerini ekrana düzgünce basmak için __str__ metodunu kullanıyoruz 
    def __str__(self):
        return f"Ad: {self.ad} | Tür: {self.tur} | Yoğunluk: {self.p} | Mukavemet: {self.s} | Esneklik: {self.e} | Sıcaklık: {self.t}"

veritabani = [] # Tüm malzemeleri bu listede saklayacağız 

# 1. Menü seçeneği: Yeni malzeme ekleme fonksiyonu 
def malzeme_ekle():
    try:
        # Kullanıcıdan tek tek özellikler alınıyor
        ad = input("Malzeme Adı: ")
        tur = input("Türü: ")
        p = float(input("Yoğunluk: "))
        s = float(input("Mukavemet: "))
        e = float(input("Esneklik: "))
        t = float(input("Sıcaklık: "))
        # Yeni bir nesne oluşturup listeye ekliyoruz
        veritabani.append(Malzeme(ad, tur, p, s, e, t))
        print("Malzeme listeye eklendi.")
    except: # Hatalı giriş yapılırsa programın çökmesini engeller 
        print("Hata: Lütfen sayısal değerleri doğru giriniz!")

# 2. Menü seçeneği: Listeleme fonksiyonu 
def listele():
    if not veritabani:
        print("Liste boş, lütfen önce veri yükleyin.")
    else:
        # Liste içindeki her malzemeyi sırayla ekrana basar
        for m in veritabani:
            print(m)

# 3. Menü seçeneği: Arama fonksiyonu 
def malzeme_ara():
    anahtar = input("Aranacak malzeme adı veya türü: ").lower()
    bulundu = False
    for m in veritabani:
        # İsim veya tür eşleşirse bilgileri gösterir
        if anahtar == m.ad.lower() or anahtar == m.tur.lower():
            print("Bulunan Malzeme:", m)
            bulundu = True
    if not bulundu:
        print("bulunamadı") # Aranan veri yoksa bu uyarıyı verir 

# 4. Menü seçeneği: Seviye belirleme fonksiyonu 
def seviye_belirle():
    for m in veritabani:
        # Mukavemet (s) değerine göre sınıflandırma 
        if m.s < 100: s_sev = "düşük"
        elif 100 <= m.s <= 300: s_sev = "orta"
        else: s_sev = "yüksek"
        
        # Esneklik (e) değerine göre sınıflandırma 
        e_sev = "sert" if m.e > 150 else "esnek"
        
        print(f"Malzeme: {m.ad} -> Mukavemet: {s_sev}, Esneklik: {e_sev}")

# 5. Gelişmiş analizler alt menüsü 
def analiz_menusu():
    while True:
        print("\n--- Gelişmiş Analizler ---")
        print("5.1. En iyisi\n5.2. Bozunum Hesapla\n5.3. Filtreleme\n5.4. Tür Listesi\n0. Geri")
        sec = input("Seçim yapınız: ")
        
        if sec == "5.1": # En verimli malzemeyi bulur 
            if veritabani:
                en_iyi = veritabani[0]
                for m in veritabani:
                    # Mukavemet / Yoğunluk oranına bakar
                    if (m.s / m.p) > (en_iyi.s / en_iyi.p): en_iyi = m
                print("En Verimli Malzeme:", en_iyi)
        elif sec == "5.2": # Malzeme bozunum miktarını hesaplar 
            bozunum_hesabı()
        elif sec == "5.3": # Mukavemet filtreleme yapar 
            limit = float(input("Minimum mukavemet: "))
            for m in veritabani:
                if m.s > limit: print(m)
        elif sec == "5.4": # Benzersiz türleri set kullanarak listeler 
            turler = {m.tur for m in veritabani}
            print("Benzersiz Türler:", turler)
        elif sec == "0": break

# Matematiksel bozunum formülü fonksiyonu 
def bozunum_hesabı():
    try:
        isim = input("Hesaplanacak malzeme adı: ")
        m = None
        for x in veritabani:
            if x.ad == isim: m = x
            
        if m:
            C = float(input("C katsayısı: "))
            y = float(input("Sıcaklık hassasiyeti: "))
            t = float(input("Bozunum süresi: "))
            m_i = int(input("Maksimum iterasyon: "))
            
            # Formüldeki k değerini hesaplıyoruz 
            k = C * (m.s / (m.e * m.p)) * (1 + y * (m.t - 20))
            toplam_d = 0
            # Toplam sembolü içindeki döngü 
            for i in range(1, m_i + 1):
                # Faktöriyel hesabı yapıyoruz
                fakt = 1
                for j in range(1, i + 1): fakt *= j
                # Formülün uygulanması 
                toplam_d += ((-1)**(i+1) * (k*t)**i) / fakt
            print(f"D(t) Sonucu: {toplam_d:.6f}")
    except: print("Hesaplamada hata oluştu!")

# 6. Menü seçeneği: Dosyaya yazma işlemi 
def kaydet():
    try:
        dosya_yolu = r'C:\Users\HP\Desktop\kod odev\malzemeler.csv'
        with open(dosya_yolu, 'w', newline='', encoding='utf-8') as f:
            yazar = csv.writer(f)
            for m in veritabani:
                # Malzeme özelliklerini tek tek sütunlara yazar
                yazar.writerow([m.ad, m.tur, m.p, m.s, m.e, m.t])
        print("Başarıyla kaydedildi.")
    except: print("Kaydetme hatası!")

# 7. Menü seçeneği: Dosyadan okuma işlemi 
def yukle():
    try:
        veritabani.clear() # Listeyi sıfırlayıp dosyadan taze verileri çekiyoruz
        dosya_yolu = r'C:\Users\HP\Desktop\kod odev\malzemeler.csv'
        with open(dosya_yolu, 'r', encoding='utf-8') as f:
            okuyucu = csv.reader(f)
            for s in okuyucu:
                if s:
                    # CSV'den gelen verileri Malzeme nesnesine dönüştürüyoruz
                    veritabani.append(Malzeme(s[0], s[1], float(s[2]), float(s[3]), float(s[4]), float(s[5])))
        print("Veriler yüklendi.")
    except: print("Yükleme hatası! Dosya yolunu kontrol edin.")

# Programın ana döngüsü ve menüsü 
def ana_menu():
    while True:
        print("\n=== ANA MENÜ ===")
        print("1. Malzeme Ekle\n2. Listele\n3. Ara\n4. Seviyeler\n5. Analizler\n6. Kaydet\n7. Yükle\n8. Çıkış")
        
        secim = input("Seçiminiz (1-8): ")
        if secim == "1": malzeme_ekle()
        elif secim == "2": listele()
        elif secim == "3": malzeme_ara()
        elif secim == "4": seviye_belirle()
        elif secim == "5": analiz_menusu()
        elif secim == "6": kaydet()
        elif secim == "7": yukle()
        elif secim == "8": break # Programdan çıkış yapar 

if __name__ == "__main__":
    ana_menu() # Programı buradan başlatıyoruz