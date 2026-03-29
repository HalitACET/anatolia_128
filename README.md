# Anatolia-128

Eğitim amaçlı tasarlanmış, 128 bitlik özel bir blok şifreleme algoritmasıdır. AES'in temel yapı taşlarını (XOR karıştırma, ikame, permütasyon) minimal ve anlaşılır bir Python uygulamasında bir araya getirir.

## Öne Çıkanlar

- **4 Aşamalı Şifreleme Hattı:** Initial XOR → Modüler İkame (+7 mod 256) → Permütasyon (ters çevirme + blok takası) → Final XOR
- **SHA-256 Tabanlı Anahtar Üretimi:** Kullanıcı parolasından `hashlib.sha256` ile deterministik 128-bit anahtar türetimi
- **Çığ Etkisi (Avalanche Effect) Testi:** Anahtarda tek bit değişikliğinin şifreli çıktıyı tamamen bozduğunu doğrulayan senaryo
- **Simetrik Şifreleme:** Şifreleme adımlarının tersine uygulanmasıyla doğrudan deşifreleme desteği
- **Erken Prototip Dahil:** `simple_swap_8.py` — algoritmanın 8-byte'lık önceki tasarım aşamasını belgeler

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)

Yalnızca Python standart kütüphanesi kullanılmıştır (`hashlib`). Harici bağımlılık yoktur.

## Kurulum ve Çalıştırma

```bash
# Python 3.x gereklidir, kurulum adımı yoktur
python anatolia_128.py
```

Çalıştırma sonrası iki test senaryosu otomatik olarak işlenir:

```
TEST 1 — Basit Doğrulama   : Şifreleme → Deşifreleme döngüsünün orijinal metni geri verdiğini kanıtlar
TEST 2 — Anahtar Hassasiyeti: Anahtarda 1 bit değişikliğinin geçersiz çıktı ürettiğini gösterir (Çığ Etkisi)
```

Erken prototip için:

```bash
python simple_swap_8.py
```

## Algoritma Tasarımı

Şifreleme, 128-bit (16 byte) düz metin bloğu ve SHA-256 türetimli 128-bit anahtar üzerinde 4 adımda çalışır:

| Adım | İşlem | Açıklama |
|------|-------|----------|
| 1 | XOR (Initial Key Mixing) | Her bayt, anahtar baytıyla XOR'lanır |
| 2 | İkame — `(x + 7) mod 256` | Modüler aritmetik ile doğrusallık kırılır |
| 3 | Permütasyon | Dizi ters çevrilir; ilk ve son 8 byte yer değiştirir |
| 4 | XOR (Final Key Mixing) | Anahtar tekrar uygulanarak çıktı tamamlanır |

Deşifreleme, bu adımların tam tersiyle gerçekleştirilir: XOR → Ters Permütasyon → `(x − 7) mod 256` → XOR.

## Proje Yapısı

```
anatolia_128/
├── anatolia_128.py          # Ana algoritma: Anahtar_Uret, Sifrele, Desifrele
├── simple_swap_8.py         # 8-byte'lık erken prototip
├── tasarim_raporu_anatolia_128.md  # Matematiksel şartname ve akış şemaları
└── Anatolia_128_Tasarim_Raporu.pdf # Resmi tasarım raporu
```

## Öğrendiklerim

Bu proje, kriptografinin temel kavramlarını — **confusion** (ikame ile yayılma bozma) ve **diffusion** (permütasyon ile bit yayılımı) — pratikte incelemek amacıyla Bilgi Sistemleri ve Güvenliği Laboratuvarı kapsamında geliştirilmiştir. Gerçek dünyada bu özelliklerin birden fazla tur ve karmaşık S-Box'larla nasıl güçlendirildiği, AES ile kıyaslamalı olarak çalışıldı.

> ⚠️ Bu algoritma yalnızca eğitim amaçlıdır. Üretim ortamında kullanılmamalıdır.
