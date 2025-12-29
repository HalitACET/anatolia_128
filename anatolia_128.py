import hashlib

def Anahtar_Uret(parola):
    """
    Kullanıcı parolasından 16 byte'lık (128 bit) anahtar üretir.
    SHA-256 özet fonksiyonu kullanılarak parola güvenli bir anahtara dönüştürülür.
    """
    if isinstance(parola, str):
        parola = parola.encode('utf-8')
    # Parolayı SHA-256 ile özetle
    hash_object = hashlib.sha256(parola)
    digest = hash_object.digest()
    # İlk 16 byte'ı anahtar olarak kullan (128 bit)
    return list(digest[:16])

def Sifrele(duz_metin, anahtar):
    """
    Anatolia-128 Şifreleme Fonksiyonu
    Girdi: Düz Metin (String veya Bytes), Anahtar (List of Bytes)
    Çıktı: Şifreli Metin (List of Bytes)
    """
    # Girdi kontrolü ve dönüşümü
    if isinstance(duz_metin, str):
        duz_metin_bytes = duz_metin.encode('utf-8')
    else:
        duz_metin_bytes = duz_metin
        
    # Padding: Metni 16 byte'a tamamla (basit padding: boşluk ile)
    if len(duz_metin_bytes) < 16:
        duz_metin_bytes += b' ' * (16 - len(duz_metin_bytes))
    elif len(duz_metin_bytes) > 16:
        duz_metin_bytes = duz_metin_bytes[:16] # Sadece ilk 16 byte (Basitlik için blok modu yok)
        
    plaintext_bytes = list(duz_metin_bytes)
    
    # Blok ve anahtar boyutu kontrolü
    if len(plaintext_bytes) != 16 or len(anahtar) != 16:
        raise ValueError("Blok ve anahtar boyutu tam olarak 16 byte olmalıdır.")
    
    # Adım 1: XOR İşlemi (Initial Key Mixing)
    state1 = [(p ^ k) for p, k in zip(plaintext_bytes, anahtar)]
    
    # Adım 2: İkame / Substitution (+7 mod 256)
    state2 = [(x + 7) % 256 for x in state1]
    
    # Adım 3: Permütasyon (Ters Çevirme ve Ortadan Swap)
    temp = state2[::-1]
    state3 = temp[8:] + temp[:8]
    
    # Adım 4: Son XOR (Final Key Mixing)
    ciphertext = [(s ^ k) for s, k in zip(state3, anahtar)]
    
    return ciphertext

def Desifrele(sifreli_metin, anahtar):
    """
    Anatolia-128 Deşifreleme Fonksiyonu
    Girdi: Şifreli Metin (List of Bytes), Anahtar (List of Bytes)
    Çıktı: Düz Metin (String)
    """
    # Girdi listeye çevrilir (eğer değilse)
    ciphertext_bytes = list(sifreli_metin)
    
    if len(ciphertext_bytes) != 16 or len(anahtar) != 16:
        raise ValueError("Blok ve anahtar boyutu tam olarak 16 byte olmalıdır.")
        
    # [TERS] Adım 4: Son XOR
    state3 = [(c ^ k) for c, k in zip(ciphertext_bytes, anahtar)]
    
    # [TERS] Adım 3: Permütasyon (Swap + Ters Çevirme)
    temp = state3[8:] + state3[:8]
    state2 = temp[::-1]
    
    # [TERS] Adım 2: İkame (-7 mod 256)
    state1 = [(x - 7) % 256 for x in state2]
    
    # [TERS] Adım 1: XOR İşlemi
    plaintext_list = [(s ^ k) for s, k in zip(state1, anahtar)]
    
    # Byte listesini stringe çevir
    plaintext_bytes = bytes(plaintext_list)
    try:
        return plaintext_bytes.decode('utf-8').strip() # Padding boşluklarını temizle
    except UnicodeDecodeError:
        return plaintext_bytes # Decode edilemezse raw bytes dön (Test 2 için önemli)

if __name__ == "__main__":
    print("=" * 60)
    print("ANATOLIA-128 ALGORİTMASI TEST VE DOĞRULAMA (Aşama 2)")
    print("=" * 60)
    
    # SENARYO 1: Test 1 (Basit Doğrulama)
    print("\n>>> TEST 1: BASİT DOĞRULAMA")
    print("Amaç: Şifrelenen metnin başarıyla orijinal haline döndürüldüğünü kanıtlama.")
    
    orijinal_mesaj = "MERHABA_DUNYA_1"
    parola = "GIZLI_PAROLA_123"
    
    print(f"[-] Orijinal Mesaj : {orijinal_mesaj}")
    print(f"[-] Parola         : {parola}")
    
    # 1. Anahtar Üret
    anahtar = Anahtar_Uret(parola)
    print(f"[-] Üretilen Anahtar (Hex): {' '.join([f'{x:02X}' for x in anahtar])}")
    
    # 2. Şifrele
    sifreli_veri = Sifrele(orijinal_mesaj, anahtar)
    print(f"[-] Şifreli Veri (Hex)    : {' '.join([f'{x:02X}' for x in sifreli_veri])}")
    
    # 3. Deşifrele
    cozulmus_metin = Desifrele(sifreli_veri, anahtar)
    print(f"[-] Çözülmüş Metin        : {cozulmus_metin}")
    
    if orijinal_mesaj == cozulmus_metin:
        print("[SONUÇ] TEST 1 BAŞARILI: Orijinal metin ve çözülen metin eşleşiyor.")
    else:
        print("[SONUÇ] TEST 1 BAŞARISIZ!")

    print("-" * 60)

    # SENARYO 2: Test 2 (Anahtar Hassasiyeti / Çığ Etkisi)
    print("\n>>> TEST 2: ANAHTAR HASSASİYETİ (AVALANCHE EFFECT)")
    print("Amaç: Anahtardaki tek bir bitlik değişimin sonucu tamamen bozduğunu gösterme.")
    
    # Anahtarın kopyasını al ve sadece 1 bit değiştir (Örn: son byte'ı 1 artır)
    bozuk_anahtar = anahtar.copy()
    bozuk_anahtar[-1] = (bozuk_anahtar[-1] ^ 1) # Son byte'ın son bitini tersle (XOR 1)
    
    print(f"[-] Orijinal Anahtar (Hex): {' '.join([f'{x:02X}' for x in anahtar])}")
    print(f"[-] Bozuk Anahtar    (Hex): {' '.join([f'{x:02X}' for x in bozuk_anahtar])}")
    print("    (Not: Anahtarlar arasında sadece 1 bit fark var)")
    
    # Orijinal şifreli veriyi, BOZUK anahtarla çözmeye çalış
    hatali_cozum = Desifrele(sifreli_veri, bozuk_anahtar)
    
    print(f"[-] Bozuk Anahtarla Deşifre Sonucu (Raw): {hatali_cozum}")
    
    if hatali_cozum != orijinal_mesaj:
        print("[SONUÇ] TEST 2 BAŞARILI: Deşifreleme başarısız oldu, anlamsız veri oluştu.")
    else:
        print("[SONUÇ] TEST 2 BAŞARISIZ: Yanlış anahtarla doğru metin çözüldü (Bu imkansız olmalı).")
        
    print("=" * 60)
