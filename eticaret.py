import sqlite3
import time
bağlantı = sqlite3.connect("eticaret.db")
kalem = bağlantı.cursor()


def sec1():
    def kişikayıt(ad,soyad,sehir):
        kalem.execute("INSERT INTO kısısal (ad, soyad, şehir) VALUES (?,?,?)",(ad,soyad,sehir))

        bağlantı.commit()

    def kişikayıt1():
        print("Kayıt olmak için kücük bilgiler alıcagız")
        time.sleep(1)
        isim =input("isminizi giriniz: ")
        time.sleep(1)
        soyad = input("soyadınızı giriniz: ")
        time.sleep(1)
        sehir = input("sehirin giriniz: ")
        kişikayıt(isim,soyad,sehir)
        time.sleep(1)
        print("girdiginiz bilgiler kaydedildi")
        time.sleep(2)
        print("Satım alım noktasına ilerliyorsunuz")




    print("""

    1-YENİ KAYIT OLMAM GEREK

    2-ZATEN KAYITLIYIM


    """)
    SEC1 = input("Lütfen birini seçiniz:  ")




    if SEC1 == "1":
        kişikayıt1()
    if SEC1 == "2":
        time.sleep(1)
        print("satım alım noktasına yonlendırılıyorsunuz....")
    time.sleep(1)


    print("""
    1-Teknoloji 
     
     
    
    """)
    secmek=input("Lütfen seciminizi giriniz: ")
    if secmek == "1":
        print("""
          1-Pc
          2-Telefon
          3-Tablet
        
        
        
        
        """)
        secmek2=input("LÜtfen seciminizi giriniz: ")
        if secmek2 == "1":
            pcözl()






def pcözl(): #burda yazdıgımız kod tabloda ki verileri cagırıyor fakat WHERE pc IS NOT NULL AD dedıgımız kısımda farkı olan null yazıcak kısmları eklemıyor bunu ogrenmıs olduk
    kalem.execute("SELECT pc, fıyat FROM yenı_teknolojı WHERE pc IS NOT NULL AND pc !='' ")
    bağlantı.commit()

    bilgiler=kalem.fetchall()
    if bilgiler:
        print("--- Mağzadaki Tüm Bilgisayarlar ---")
        for bilgi in bilgiler:
            pcbilgi=bilgi[0]
            fıyata=bilgi[1]
            time.sleep(1)
            print(f"Bilgisayar Adları: {pcbilgi} , Fiyatı: {fıyata} TL")

        else:
            print("Veritabanında hiç kayıtlı bir bilgisayar bulunamadı")

    time.sleep(1)
    input("SATIN ALIM İCİN 1'İ TUŞLAYINIZ: ")
    time.sleep(1)
    satınalımgosterme()

def satınalım(urun_adı):
    kalem.execute("SELECT adet FROM yenı_teknolojı WHERE pc =?", (urun_adı,))
    mevcut = kalem.fetchone()
    if mevcut:
        mevcut_adet = mevcut[0]
        if mevcut_adet > 1:
                yeni_adet = mevcut_adet - 1
                kalem.execute("UPDATE  yenı_teknolojı SET adet = ? WHERE pc = ?", (yeni_adet, urun_adı))
                bağlantı.commit()
                time.sleep(1)
                print(f"Satın alma başarılı kalan stok ({urun_adı}): {yeni_adet}")
        elif mevcut_adet == 1:
                kalem.execute("DELETE FORM yenı_teknolojı WHERE pc=?", (urun_adı,))
                bağlantı.commit()
                time.sleep(1)
                print(f"Son '{urun_adı}' satıldı ve stok ükendiği için veritabanından kaldırıldı.")
    else:

            print(f"Stokta '{urun_adı}' adında bir ürün bulunamadı!")

def satınalımgosterme():

    time.sleep(1)
    isimler1 = input("Lütfen almak istediğiniz bilgisayarın adını giriniz: ")
    satınalım(isimler1)






















def sec2():
    print("""
    ***************************************
         -çalışan statüsündesiniz-
    ***************************************         
    """)
    DOGRU_KULLANICI = "ysf123"
    DOGRU_SIFRE="mt123"
    hak =3
    while hak > 0:
        kullanıcı_adı= input("Kullanıcı adını giriniz: ")
        sifre = input("Şifrenizi giriniz: ")

        if kullanıcı_adı == DOGRU_KULLANICI and sifre == DOGRU_SIFRE:
            print(" Giriş başarılı! Sisteme geciliyor... ")
            break
        else:
            hak -= 1
            if hak > 0:
                print("Hatalı kullanıcı Adı ve şifre! Kalan hakkınız:" ,hak)
                print("Tekrar deneyiniz?")
            else:
                print(" 3 defa hatalı giriş yaptınız. Erişim engellendi! ")



    print("""
    ****************************************
        1-Teknoloji (Bilgisayar,Tablet,telefon)
        #buraya bi kac bişi daha eklicektima ama tekrar cok dusecegim ve kısıtlı zamanım oldugundan dolayı 
        daha fazla opsiyon sunmak sacma geldi






      """)
    a = input("İlermeke istediğiniz pencereye ilerleyin:")
    def tekno(pc,fiyat,adet):
        kalem.execute("INSERT INTO yenı_teknolojı (pc,fıyat,adet) VALUES (?,?,?)", (pc,fiyat,adet))
        bağlantı.commit()
    def tekno1():
        print("Bilgisayar ürünleri için girmeniz bilgiler geliyor....")
        time.sleep(1)
        bilgiad=input("Bilgisayarın adını giriniz: ")
        time.sleep(1)
        bilgifiyat =input("Bilgisayarın fiyatını giriniz: ")
        time.sleep(1)
        bilgiadet=input("Bilgisayarın adetiniz giriniz: ")
        time.sleep(1)
        tekno(bilgiad,bilgifiyat,bilgiadet)
        print("Girdiginiz bilgiler kaydedildi")




    def teknodeğişim1():
        time.sleep(1)

        print("Değişim ekranı geliyor...")
        time.sleep(1)
        degişecek_pc =input("Hangi bilgisayarı fiyatını değiştirmek istiyorsanız adını giriniz: ")
        time.sleep(1)
        fiyat_degişim =input("Yeni fiyatınızı giriniz: ")
        time.sleep(1)
        adet_degişim=input("Yeni adet sayısını giriniz: ")
        #burda kalem.execute satırını en başa yazsaydım kod calışmazdı aklında bulunsun!!!!
        kalem.execute("UPDATE yenı_teknolojı SET fıyat= ?, adet= ? WHERE pc = ?", (fiyat_degişim,adet_degişim,degişecek_pc,))
        #yukarıda parameters icine yazdıgın parametereler set icine yazdıgın sırada olmalı yoksa kod dogru calısır fakat sql de goremezsin!!!!
        bağlantı.commit()
        print("Girdiginiz bilgiler kaydedildi  !!!")



    def telefon(telefon1, fiyat1, adet2):
        kalem.execute("INSERT INTO yenı_teknolojı (telefon,fıyat,adet) VALUES (?,?,?)", (telefon1, fiyat1, adet2))
        bağlantı.commit()
    def telefon1():
        print("Telefon ürünleri için girmeniz bilgiler geliyor....")
        time.sleep(1)
        bilgiad1 = input("Telefonun adını giriniz: ")
        time.sleep(1)
        bilgifiyat1 = input("Telefonun fiyatını giriniz: ")
        time.sleep(1)
        bilgiadet1 = input("Telefonun adetiniz giriniz: ")
        time.sleep(1)
        telefon(bilgiad1, bilgifiyat1, bilgiadet1)
        print("Girdiginiz bilgiler kaydedildi")



    def telefondeğişim():
        time.sleep(1)

        print("Değişim ekranı geliyor...")
        time.sleep(1)
        degişecek_telefon = input("Hangi telefonun fiyatını değiştirmek istiyorsanız adını giriniz: ")
        time.sleep(1)
        fiyat_degişim1 = input("Yeni fiyatınızı giriniz: ")
        time.sleep(1)
        adet_degişim1 = input("Yeni adet sayısını giriniz: ")
        # burda kalem.execute satırını en başa yazsaydım kod calışmazdı aklında bulunsun!!!!
        kalem.execute("UPDATE yenı_teknolojı SET fıyat= ?, adet= ? WHERE telefon = ?",
                      (fiyat_degişim1, adet_degişim1, degişecek_telefon,))
        # yukarıda parameters icine yazdıgın parametereler set icine yazdıgın sırada olmalı yoksa kod dogru calısır fakat sql de goremezsin!!!!
        bağlantı.commit()
        print("Girdiginiz bilgiler kaydedildi  !!!")







    def goster():
        print("""
           1-Bilgisayarlar için ürün fiyat bilgi girme veya değiştirme
           2-Telefon için ürün fiyat bilgi girme veya değiştirme
           3-Tablet için ürün fiyat bilgi girme veya değiştirme
        
        """)


        selam=input("Seciminizi lütfen giriniz: ")
        if selam == "1":
            goster1()
        if selam == "2":
            goster2()
        if selam == "3":
            goster3()




    def goster2():
        print("""
        1-yeni,ürün,fiyat,adet belirleme
        
        2-Eski ürün üzerinde adet,fiyat belirleme
         
        
        
        
        """)
        secim1=input("Seciminizi giriniz: ")
        if secim1 == "1":
            telefon1()
        if secim1 == "2":
            telefondeğişim()



    def goster3():
         print("""
          1-yeni,ürün,fiyat,adet belirleme

         2-Eski ürün üzerinde adet,fiyat belirleme




                 """)

         secim2 = input("Seciminizi giriniz: ")
         if secim2 == "1":
             tablet1()
         if secim2 == "2":
             tabletdeğişim()







    def tablet(tablet1, fiyat2, adet3):
            kalem.execute("INSERT INTO yenı_teknolojı (tablet,fıyat,adet) VALUES (?,?,?)", (tablet1, fiyat2, adet3))
            bağlantı.commit()
    def tablet1():
        print("Tablet ürünleri için girmeniz bilgiler geliyor....")
        time.sleep(1)
        bilgiad2 = input("Tablet adını giriniz: ")
        time.sleep(1)
        bilgifiyat2 = input("Tablet fiyatını giriniz: ")
        time.sleep(1)
        bilgiadet2 = input("Tablet adetiniz giriniz: ")
        time.sleep(1)
        tablet(bilgiad2, bilgifiyat2, bilgiadet2)
        print("Girdiginiz bilgiler kaydedildi")

    def tabletdeğişim():
            time.sleep(1)
            print("Değişim ekranı geliyor...")
            time.sleep(1)
            degişecek_tablet = input("Hangi telefonun fiyatını değiştirmek istiyorsanız adını giriniz: ")
            time.sleep(1)
            fiyat_degişim2 = input("Yeni fiyatınızı giriniz: ")
            time.sleep(1)
            adet_degişim2 = input("Yeni adet sayısını giriniz: ")
            # burda kalem.execute satırını en başa yazsaydım kod calışmazdı aklında bulunsun!!!!
            kalem.execute("UPDATE yenı_teknolojı SET fıyat= ?, adet= ? WHERE tablet = ?",
                          (fiyat_degişim2, adet_degişim2, degişecek_tablet,))
            # yukarıda parameters icine yazdıgın parametereler set icine yazdıgın sırada olmalı yoksa kod dogru calısır fakat sql de goremezsin!!!!
            bağlantı.commit()
            print("Girdiginiz bilgiler kaydedildi  !!!")

    def goster1():
        print("""
        1-yeni,ürün,fiyat,adet belirleme
        
        2-Eski ürün üzerinde adet,fiyat belirleme
         
        
        
        
        """)
        secim=input("Seciminizi giriniz: ")
        if secim=="1":
            tekno1()
        if secim=="2":
            teknodeğişim1()










    if a =="1":
        goster()

































print("""
     
     1- Satım Alımlar 
     
     2-Personel giriş (ürün,fiyat)
     
     3-SİO Bölümü
     
 
 """)
sec =input("Lütfen birini seçiniz:  ")


if sec =="1":
    sec1()
if sec =="2":
    sec2()





bağlantı.commit()
bağlantı.close()