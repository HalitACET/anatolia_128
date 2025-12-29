# Aşama 1: Tasarım Raporu - Anatolia-128

Bölüm: Bilgi Sistemleri ve Güvenliği Laboratuvarı
Tarih: 12.12.2025

## 1. Algoritmanın Adı
**Anatolia-128**

## 2. Gerekçe ve Felsefe
Bu algoritma, modern şifreleme standartlarının (AES gibi) temel prensiplerini basit ama etkili bir yapıda birleştirmeyi amaçlar.
*   **Algoritma Tipi:** Blok Şifre (Block Cipher). Veri bütünlüğünü sağlamak ve blok seviyesinde karıştırma (diffusion) yapabilmek için tercih edilmiştir.
*   **Anahtar ve Blok Boyutu:** 128 bit (16 Byte). Güvenlik ve performans dengesi için endüstri standardı boyutu seçilmiştir.
*   **Tasarım Felsefesini Oluşturan Saldırı Dayanıklılığı:**
    *   **Doğrusal Saldırılara Karşı (Lineer Kriptanaliz):** XOR işleminin doğrusallığını kırmak için Modüler Aritmetik ($+7 \mod 256$) kullanılarak İkame (Substitution) katmanı eklenmiştir.
    *   **Diferansiyel Saldırılara Karşı:** Blok içi yer değiştirme (Permütasyon) ile bir bayttaki değişimin diğer adımlarda farklı konumlara yayılması (Avalanche Effect) hedeflenmiştir.

## 3. Detaylı Şema (Akış Şeması)

Algoritmanın şifreleme süreci aşağıdaki gibidir:

```mermaid
graph TD
    Start([Başlat]) --> Input[Girdi: 128-bit Blok (P) & 128-bit Anahtar (K)]
    Input --> S1[Adım 1: XOR İşlemi<br/>(Initial Key Mixing)]
    S1 --> S2[Adım 2: İkame / Substitution<br/>(Her bayta +7 ekle mod 256)]
    S2 --> S3[Adım 3: Permütasyon / Yer Değiştirme<br/>(Bloku Ters Çevir ve İkiye Bölüp Yer Değiştir)]
    S3 --> S4[Adım 4: Son XOR<br/>(Final Key Mixing)]
    S4 --> End([Şifreli Metin (C)])

    style Start fill:#f9f,stroke:#333
    style End fill:#f9f,stroke:#333
    style S1 fill:#fff,stroke:#333
    style S2 fill:#dfd,stroke:#333
    style S3 fill:#ffd,stroke:#333
    style S4 fill:#fff,stroke:#333

### Deşifreleme Süreci (Decryption)

```mermaid
graph TD
    Start([Başlat]) --> Input[Girdi: 128-bit Şifreli Metin (C) & Anahtar (K)]
    Input --> S1[Adım 1: XOR İşlemi<br/>(Inverse Final Mixing)]
    S1 --> S2[Adım 2: Ters Permütasyon<br/>(Swap ve Ters Çevirme)]
    S2 --> S3[Adım 3: Ters İkame / Inverse Sub<br/>(Her bayttan 7 çıkar mod 256)]
    S3 --> S4[Adım 4: Son XOR<br/>(Inverse Initial Mixing)]
    S4 --> End([Düz Metin (P)])

    style Start fill:#f9f,stroke:#333
    style End fill:#f9f,stroke:#333
    style S1 fill:#fff,stroke:#333
    style S2 fill:#ffd,stroke:#333
    style S3 fill:#dfd,stroke:#333
    style S4 fill:#fff,stroke:#333
```
```

## 4. Matematiksel Fonksiyonlar (Tasarım Şartnamesi)

Algoritma $P$ (Plaintext) ve $K$ (Key) girdilerini alır. Her biri 16 baytlık dizilerdir ($P = [p_0, p_1, ..., p_{15}]$).

### Adım 1: Ön Karıştırma (XOR)
Her veri baytı, anahtarın karşılık gelen baytı ile XOR işlemine girer.
$$ State1_i = P_i \oplus K_i \quad (0 \le i \le 15) $$

### Adım 2: İkame (Substitution) - Doğrusallığı Bozma
Her baytın değerine sabit bir sayı eklenerek modüler aritmetik uygulanır. Bu, basit bir S-Box görevi görür.
$$ State2_i = (State1_i + 7) \mod 256 $$

### Adım 3: Permütasyon (Diffusion)
Dizinin sırası değiştirilerek yayılma etkisi yaratılır.
1.  **Ters Çevirme (Reverse):** Dizi baştan sona ters çevrilir.
    $$ Temp = Reverse(State2) $$
2.  **Blok Takası (Swap):** İlk 8 bayt ile son 8 bayt yer değiştirir.
    $$ State3 = [Temp_8...Temp_{15}, Temp_0...Temp_7] $$

### Adım 4: Son Karıştırma
Sonuç tekrar anahtar ile XOR işlemine tabi tutulur.
$$ C_i = State3_i \oplus K_i $$

**Sonuç:** $C$ (Ciphertext) elde edilir.
