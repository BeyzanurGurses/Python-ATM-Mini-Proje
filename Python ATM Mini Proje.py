# ============================================
#  Python ATM Mini Proje  |  NURCODE.WEB
#  Konular: değişkenler, girdi/çıktı, operatörler,
#  if-else, while döngüsü, fonksiyonlar
# ============================================

BAKIYE_LIMITI = 50000      # Hesapta tutulabilecek en yüksek bakiye (TL)
CEKIM_LIMITI = 5000        # Tek seferde çekilebilecek en yüksek tutar (TL)
PIN_HAKKI = 3              # Hatalı PIN deneme hakkı

# Çoklu kullanıcı: her kullanıcının PIN'i, bakiyesi ve işlem geçmişi ayrıdır.
# Bunlar örnek verilerdir. Program kapanınca değişiklikler sıfırlanır.
kullanicilar = {
    "ayse": {"pin": "1234", "bakiye": 1000, "gecmis": []},
    "mehmet": {"pin": "5678", "bakiye": 2500, "gecmis": []},
}


def tutar_al(mesaj):
    """Kullanıcıdan pozitif bir tam sayı alır. Geçersizse 0 döndürür."""
    giris = input(mesaj).strip()
    if giris.isdecimal() and int(giris) > 0:
        return int(giris)
    print("Geçersiz tutar! Sıfırdan büyük bir tam sayı girin.")
    return 0


def login():
    """Kullanıcı adı ve PIN doğrulaması yapar."""
    ad = input("\nKullanıcı adı (kapatmak için q): ").strip().lower()
    if ad == "q":
        return "q"
    if ad not in kullanicilar:
        print("Kullanıcı bulunamadı.")
        return None

    kullanici = kullanicilar[ad]
    if kullanici.get("bloke"):
        print("Bu kart bloke edilmiştir.")
        return None

    hak = PIN_HAKKI
    while hak > 0:
        if input("PIN: ").strip() == kullanici["pin"]:
            print(f"Hoş geldiniz, {ad.title()}!")
            return ad
        hak -= 1
        print(f"Hatalı PIN! Kalan hak: {hak}")

    kullanici["bloke"] = True
    print("Kartınız bloke edildi.")
    return None


def show_menu():
    """ATM menüsünü gösterir."""
    print("\n===== ATM SİSTEMİ =====")
    print("1 - Bakiye Sorgulama")
    print("2 - Para Yatırma")
    print("3 - Para Çekme")
    print("4 - İşlem Geçmişi")
    print("5 - Çıkış")


def check_balance(kullanici):
    """Güncel bakiyeyi gösterir."""
    print(f"Güncel Bakiye: {kullanici['bakiye']} TL")


def deposit(kullanici):
    """Hesaba para yatırır."""
    tutar = tutar_al("Yatırılacak tutar: ")
    if tutar == 0:
        return
    if kullanici["bakiye"] + tutar > BAKIYE_LIMITI:
        print(f"Bakiye limiti aşılamaz ({BAKIYE_LIMITI} TL).")
        return
    kullanici["bakiye"] += tutar
    kullanici["gecmis"].append(f"Yatırma: +{tutar} TL")
    print(f"Güncellenen Bakiye: {kullanici['bakiye']} TL")


def withdraw(kullanici):
    """Hesaptan para çeker."""
    tutar = tutar_al("Çekilecek tutar: ")
    if tutar == 0:
        return
    if tutar > CEKIM_LIMITI:
        print(f"Tek seferde en fazla {CEKIM_LIMITI} TL çekebilirsiniz.")
    elif tutar > kullanici["bakiye"]:
        print("Yetersiz bakiye!")
    else:
        kullanici["bakiye"] -= tutar
        kullanici["gecmis"].append(f"Çekme: -{tutar} TL")
        print(f"Kalan Bakiye: {kullanici['bakiye']} TL")


def show_history(kullanici):
    """İşlem geçmişini listeler."""
    if not kullanici["gecmis"]:
        print("Henüz işlem yok.")
        return
    print("--- İşlem Geçmişi ---")
    for islem in kullanici["gecmis"]:
        print(islem)


def main():
    """Ana program akışı."""
    print("ATM'mize hoş geldiniz!")
    while True:
        ad = login()
        if ad == "q":
            break
        if ad is None:
            continue

        kullanici = kullanicilar[ad]
        while True:
            show_menu()
            secim = input("Seçiminiz: ").strip()

            if secim == "1":
                check_balance(kullanici)
            elif secim == "2":
                deposit(kullanici)
            elif secim == "3":
                withdraw(kullanici)
            elif secim == "4":
                show_history(kullanici)
            elif secim == "5":
                print("ATM sistemimizi kullandığınız için teşekkürler!")
                print("Yine bekleriz!")
                break
            else:
                print("Geçersiz seçim! 1-5 arasında bir sayı girin.")


if __name__ == "__main__":
    main()
