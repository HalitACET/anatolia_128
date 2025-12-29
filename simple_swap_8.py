def simple_swap_8(plaintext, key):
    print(f"Düz Metin: {plaintext}")
    print(f"Anahtar:   {key}")
    
    # 1. ADIM: ASCII Dönüşümü
    pt_ascii = [ord(c) for c in plaintext]
    key_ascii = [ord(c) for c in key]
    
    print("\n1. ADIM: ASCII Değerleri")
    for char, val in zip(plaintext, pt_ascii):
        print(f"{char}: {val}")
    print("-" * 20)
    for char, val in zip(key, key_ascii):
        print(f"{char}: {val}")
        
    # 2. ADIM: 1. Tur Kaydırma (Düz Metin + Anahtar)
    round1_result = []
    print("\n2. ADIM: 1. Tur Kaydırma (Toplama)")
    for p, k in zip(pt_ascii, key_ascii):
        sum_val = p + k
        round1_result.append(sum_val)
        print(f"{p} + {k} = {sum_val}")
        
    print(f"1. Tur Sonuçları: {round1_result}")
    
    # 3. ADIM: Permütasyon (Ters Çevirme)
    permuted = round1_result[::-1]
    print("\n3. ADIM: Permütasyon (Ters Çevirme)")
    print(f"Önceki Dizi: {round1_result}")
    print(f"Ters Hali:   {permuted}")
    
    # 4. ADIM: 2. Tur Kaydırma (Permütasyon + Anahtar)
    round2_result = []
    print("\n4. ADIM: 2. Tur Kaydırma (Tekrar Toplama)")
    print("Dizi\tAnahtar\tToplam")
    for p, k in zip(permuted, key_ascii):
        sum_val = p + k
        round2_result.append(sum_val)
        print(f"{p}\t{k}\t{sum_val}")
        
    print(f"\nSonuç: Şifreli Metin (Sayısal): {round2_result}")
    return round2_result

if __name__ == "__main__":
    plaintext = "MERHABAA"
    key = "KODLARIM"
    simple_swap_8(plaintext, key)
