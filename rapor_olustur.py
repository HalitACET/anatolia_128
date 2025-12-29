
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_report():
    document = Document()
    
    # Başlık
    title = document.add_heading('Aşama 1: Tasarım Raporu - Anatolia-128', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    document.add_paragraph('Bölüm: Bilgi Sistemleri ve Güvenliği Laboratuvarı')
    document.add_paragraph('Tarih: 12.12.2025')
    
    # 1. Algoritmanın Adı
    document.add_heading('1. Algoritmanın Adı', level=1)
    p = document.add_paragraph()
    run = p.add_run('Anatolia-128')
    run.bold = True
    run.font.size = Pt(12)
    
    # 2. Gerekçe ve Felsefe
    document.add_heading('2. Gerekçe ve Felsefe', level=1)
    document.add_paragraph('Bu algoritma, modern şifreleme standartlarının (AES gibi) temel prensiplerini basit ama etkili bir yapıda birleştirmeyi amaçlar.')
    
    p = document.add_paragraph()
    p.add_run('Algoritma Tipi: ').bold = True
    p.add_run('Blok Şifre (Block Cipher). Veri bütünlüğünü sağlamak ve blok seviyesinde karıştırma (diffusion) yapabilmek için tercih edilmiştir.')

    p = document.add_paragraph()
    p.add_run('Anahtar ve Blok Boyutu: ').bold = True
    p.add_run('128 bit (16 Byte). Güvenlik ve performans dengesi için endüstri standardı boyutu seçilmiştir.')

    p = document.add_paragraph()
    p.add_run('Tasarım Felsefesini Oluşturan Saldırı Dayanıklılığı:').bold = True
    
    # Liste
    document.add_paragraph('Doğrusal Saldırılara Karşı (Lineer Kriptanaliz): XOR işleminin doğrusallığını kırmak için Modüler Aritmetik ($+7 \\mod 256$) kullanılarak İkame (Substitution) katmanı eklenmiştir.', style='List Bullet')
    document.add_paragraph('Diferansiyel Saldırılara Karşı: Blok içi yer değiştirme (Permütasyon) ile bir bayttaki değişimin diğer adımlarda farklı konumlara yayılması (Avalanche Effects) hedeflenmiştir.', style='List Bullet')
    
    # 3. Detaylı Şema
    document.add_heading('3. Detaylı Şema (Akış Şeması)', level=1)
    document.add_paragraph('Algoritmanın şifreleme süreci aşağıdaki gibidir:')
    
    document.add_paragraph('[BURAYA ŞİFRELEME AKIŞ ŞEMASI GÖRSELİNİ YAPIŞTIRINIZ]', style='Quote')
    
    document.add_heading('Deşifreleme Süreci (Decryption)', level=2)
    document.add_paragraph('[BURAYA DEŞİFRELEME AKIŞ ŞEMASI GÖRSELİNİ YAPIŞTIRINIZ]', style='Quote')
    
    # 4. Matematiksel Fonksiyonlar
    document.add_heading('4. Matematiksel Fonksiyonlar (Tasarım Şartnamesi)', level=1)
    document.add_paragraph('Algoritma P (Plaintext) ve K (Key) girdilerini alır. Her biri 16 baytlık dizilerdir (P = [p0, p1, ..., p15]).')
    
    document.add_heading('Adım 1: Ön Karıştırma (XOR)', level=2)
    document.add_paragraph('Her veri baytı, anahtarın karşılık gelen baytı ile XOR işlemine girer.')
    document.add_paragraph('State1[i] = P[i] XOR K[i]   (0 <= i <= 15)', style='Quote')
    
    document.add_heading('Adım 2: İkame (Substitution) - Doğrusallığı Bozma', level=2)
    document.add_paragraph('Her baytın değerine sabit bir sayı eklenerek modüler aritmetik uygulanır. Bu, basit bir S-Box görevi görür.')
    document.add_paragraph('State2[i] = (State1[i] + 7) mod 256', style='Quote')
    
    document.add_heading('Adım 3: Permütasyon (Diffusion)', level=2)
    document.add_paragraph('Dizinin sırası değiştirilerek yayılma etkisi yaratılır.')
    document.add_paragraph('1. Ters Çevirme (Reverse): Dizi baştan sona ters çevrilir.', style='List Number')
    document.add_paragraph('Temp = Reverse(State2)', style='Quote')
    document.add_paragraph('2. Blok Takası (Swap): İlk 8 bayt ile son 8 bayt yer değiştirir.', style='List Number')
    document.add_paragraph('State3 = [Temp[8]...Temp[15], Temp[0]...Temp[7]]', style='Quote')
    
    document.add_heading('Adım 4: Son Karıştırma', level=2)
    document.add_paragraph('Sonuç tekrar anahtar ile XOR işlemine tabi tutulur.')
    document.add_paragraph('C[i] = State3[i] XOR K[i]', style='Quote')
    
    p = document.add_paragraph()
    p.add_run('Sonuç: ').bold = True
    p.add_run('C (Ciphertext) elde edilir.')
    
    # Kaydet
    filename = 'Anatolia_128_Tasarim_Raporu.docx'
    document.save(filename)
    print(f"Rapor oluşturuldu: {filename}")

if __name__ == "__main__":
    try:
        create_report()
    except Exception as e:
        print(f"Hata oluştu: {e}")
