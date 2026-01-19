# Finance Quest 
# Başlangıç değişkenleri
default money = 1200
default day_cost = 0
default day_number = 1
default player_name = ""
default char_gender = ""

# Karakter tanımlamaları
define narrator = Character(None)
define mc = Character("[player_name]")
define moneta = Character("Moneta")  
# Müzik başlatma
define config.main_menu_music = "audio\crab's diner.wav"

# GÖRSEL TANIMLAMALARI
image main_menu = "gui/main_menu.png"
image kiz_gorseli = "images/kız.png"
image erkek_gorseli = "images/bg_erkekk.png"
image intro_bg = "images/kapa.png"
image oda_bg = "images/oda.png"
image okul_bg = "images/koridor 2.png"
image kafe_bg = "images/kafe.png"
image park_bg = "images/smallpark.png"
image mutfak_bg = "images/mutfak.png"
image cocuk_odasi_bg = "images/cocuk_odasi.png"
image yol_bg = "images/street.png"
image kirtasiye_bg = "images/kırtasiyee.png"
image sınıf_bg = "images/sınıf.png"

# Derecelendirme Görselleri
image result_bad = "images/3.png"
image result_medium = "images/2.png"
image result_good = "images/1.png"

## --- OYUN BAŞLANGICI ---
label start:
    play music "crabs_dinner.wav" fadein 1.0
    scene intro_bg
    
    $ player_name = renpy.input("Adın ne?", default="").strip()
    if player_name == "":
        $ player_name = "Oyuncu"
    
    "Cinsiyet seçin:"
    menu:
        "Kız":
            $ char_gender = "girl"
            show kiz_gorseli at center
        "Erkek":
            $ char_gender = "boy"
            show erkek_gorseli at center
    
    narrator "Oyuna hoşgeldin, [player_name]."
    narrator "\"Finance Quest\" Oyunlaştırılmış Akış"
    narrator "Oyun başlangıcında oyuncunun elindeki parayı (harçlık) belirtin. Diyelim ki gün başlangıcı 1200bl."
    narrator "Bu oyun, finansal kararlar alırken bilimsel bir finansal kavramla ilişkilendirerek oyunun eğitimsel hedefine doğrudan hizmet edecektir."
    
    jump day_one_start

# === 1. GÜN (Maliyet Yönetimi ve Tasarruf) ===
label day_one_start:
    $ day_cost = 0
    $ day_number = 1
    scene oda_bg
    
    narrator "{size=+10}📅 1. Gün (Maliyet Yönetimi ve Tasarruf){/size}"
    
    jump olay1_sabah_kahvaltisi

# Olay 1: Sabah Kahvaltısı (Bütçe Yönetimi)
label olay1_sabah_kahvaltisi:
    narrator "{b}Olay 1: Sabah Kahvaltısı (Bütçe Yönetimi){/b}"
    mc "Sabah erken kalktım ama kahvaltı hazırlayacak pek vaktim yok. Ne yapmalıyım?"
    narrator "Mevcut paran: [money]₺"
    
    menu:
        "A) Evde hızlıca bir şeyler hazırla. (0bl)":
            narrator "💡 Güne sıfır harcamayla başladın. Bu para gün sonunda senin kasana eklenecek."
            jump olay1_sonuc_a
        
        "B) Arkadaşlarla simit, poğaça al. Sosyalleşme pahalı. Günlük bütçeden bir miktar harcadın. (50bl)":
            $ money -= 50
            $ day_cost += 50
            narrator "Arkadaşlarla simit aldın. 50bl harcadın."
            jump olay1_sonuc_b

label olay1_sonuc_a:
    narrator "{b}✅ Bütçe Durumu Güncellemesi:{/b} Küçük tasarruflar büyük fark yaratır! Kahvaltıdan 50₺ tasarruf ettin. Günlük esnek harcaman arttı."
    jump olay2_okula_ulasim

label olay1_sonuc_b:
    narrator "{b}⚠️ Bütçe Uyarısı:{/b} Sosyal harcamalar bütçeyi hızla tüketebilir. Bu harcamayı gün sonunda not etmeyi unutma!"
    jump olay2_okula_ulasim

# Olay 2: Okula Ulaşım (Maliyet Etkinliği)
label olay2_okula_ulasim:
    scene okul_bg
    narrator "{b}Olay 2: Okula Ulaşım (Maliyet Etkinliği){/b}"
    mc "Kahvaltımı ettim. Olamaz okula geç kaldım,yok yazılabilirim. Okula nasıl gideceğim? "
    narrator "Mevcut paran: [money]₺"
    
    menu:
        "A) Yürüyerek git. (0₺) Sağlıklı ve ücretsiz bir başlangıç!":
            narrator "Yürüyerek gittin. Hem spor yaptın hem de tasarruf ettin!"
            jump olay2_sonuc_a
        
        "B) Otobüse/Dolmuşa bin. (15-25bl) En uygun maliyetli ulaşım.":
            $ transport_cost = renpy.random.randint(15, 25)
            $ money -= transport_cost
            $ day_cost += transport_cost
            narrator "Otobüse bindin. [transport_cost]₺ harcadın."
            jump olay2_sonuc_b
        
        "C) Taksi çağır. (50bl) En konforlu, en pahalı.":
            $ money -= 50
            $ day_cost += 50
            narrator "Taksi çağırdın. Konforlu ama pahalı. 50bl harcadın."
            jump olay2_sonuc_c

label olay2_sonuc_a:
    narrator "{b}💚 Harcama Tutumu:{/b} Ulaşım ihtiyacını sıfır maliyetle çözdün. Finansal hedeflerin için tutumlu bir karar!"
    jump olay3_ogle_arasi

label olay2_sonuc_b:
    narrator "{b}⚠️ Finansal Kontrol:{/b} Konforlu seçenekler hızlı tüketimi beraberinde getirir. Ulaşım masrafı yaptın."
    jump olay3_ogle_arasi

label olay2_sonuc_c:
    narrator "{b}⚠️ Finansal Kontrol:{/b} Konforlu seçenekler hızlı tüketimi beraberinde getirir. Ulaşım için lüks bir harcama yaptın."
    jump olay3_ogle_arasi

# Olay 3: Öğle Arası (Tasarruf Potansiyeli)
label olay3_ogle_arasi:
    narrator "{b}Olay 3: Öğle Arası (Tasarruf Potansiyeli){/b}"
    mc "Öğle arası geldi ve karnım aç."
    narrator "Mevcut paran: [money]₺"
    
    menu:
        "A) Evden getirdiğin yemeği ye. (0bl) En ucuz ve bütçe dostu seçenek.":
            narrator "Evden getirdiğin yemeği yedin. Harika tasarruf!"
            jump olay3_sonuc_a
        
        "B) Kantinden tost al. (110-125bl) Hızlı ve pratik ama her gün yaparsan pahalı olur.":
            $ lunch_cost = renpy.random.randint(110, 125)
            $ money -= lunch_cost
            $ day_cost += lunch_cost
            narrator "Kantinden tost aldın. [lunch_cost]bl harcadın."
            jump olay3_sonuc_b
        
        "C) Okul dışı bir yerde ye. (95-106bl) En pahalı seçenek, bütçeni zorlayabilir.":
            $ outside_cost = renpy.random.randint(95, 106)
            $ money -= outside_cost
            $ day_cost += outside_cost
            narrator "Okul dışında yemek yedin. [outside_cost]₺ harcadın."
            jump olay3_sonuc_c

label olay3_sonuc_a:
    narrator "{b}✅ Önce Kendine Öde:{/b} Bugün yemek masrafını sıfırlayarak, bu parayı Acil Durum Fonu'na veya birikimine ayırdın. Bu, disiplinli bir Bütçe Yönetimi göstergesidir."
    jump headphone

label olay3_sonuc_b:
    narrator "Kantinden tost aldın. Pratik bir seçim ama her gün böyle yapsan bütçe şişer."
    jump headphone

label olay3_sonuc_c:
    narrator "{b}⚠️ Kritik Harcama:{/b} Yüksek maliyetli öğle yemeği, bütçendeki değişken harcamayı zorladı. Harcamalarını düzenli olarak not et!"
    jump headphone

label headphone:
    scene okul_bg  
    
    moneta "Selam [player_name]! Tenefüste seni arıyordum."
    moneta "Baksana, dün çıkan o yeni 'Galaksi Z' kulaklıklarını gördün mü? Şimdiden herkeste var."
    
    mc "Aa, evet görmüştüm. Ama benim eski kulaklığım hala sağlam çalışıyor."
    
    moneta "Çalışıyor olmasına çalışıyor ama... sesi çok daha net ve bir de gürültü engelleme özelliği varmış. Bence çok havalı."
    
    mc "Doğru diyorsun ama fiyatı da bayağı yüksek. Şu anki bütçem o kadar lüks bir harcamayı kaldırmayabilir."
    
    moneta "Ne var ki bunda? Harçlığının bir kısmını ona ayırırsın, ne olmuş yani? Ayrıca 'İndirimli ürünler veya sınırlı teklifler gördüğümde, o an ihtiyacım olmasa bile satın alma dürtüsüne kapılırım.' diye düşünen tek sen misin?"

    menu:
        "Şimdilik almam, ihtiyacım değil. (Mevcut Kulaklığı Kullan)":
            jump kararsızlık
        
        "Biraz para biriktirip hemen alacağım. (200bl Kayıp / İleriki Harcama Ekle)":
            jump satin_alma

label kararsızlık:
    mc "Haklısın, ama benim önceliklerim var. Şimdilik bu bir 'istek', zorunlu bir 'ihtiyaç' değil. Paramı gelecekteki hedefim için saklayacağım."
    moneta "Peki sen bilirsin. Ama kaçırıyorsun benden söylemesi."
    
    narrator "✅ Finansal Okuryazarlık: Bu karar, bir ürünü almadan önce onun bir İHTİYAÇ mı yoksa sadece bir İSTEK mi olduğunu dikkatlice düşündüğünüzü gösterir."
    
    jump olay4_enflasyon

label satin_alma:
    mc "Aslında haklısın, bende alayım bari! Belki bir daha böyle bir indirim gelmez. Biriktirdiğim 200bl'yi hemen ayıracağım."
    moneta "İşte şimdi doğru karar! Pişman olmayacaksın."
    
    $ money -= 200
    $ day_cost += 200
    
    narrator "⚠️ Finansal Hata: 'İndirimli ürünler' gördüğünüzde, o an ihtiyacınız olmasa bile satın alma dürtüsüne kapılmak, bütçe yönetimini zora sokan en yaygın hatalardan biridir."
    
    jump olay4_enflasyon

# Olay 4: Enflasyon Gözlemi (Finansal Bilgi)
label olay4_enflasyon:
    if char_gender == "girl":
        narrator "[player_name] (kendine söylenerek) Yemek fiyatlarına zam gelmiş!"
    else:
        narrator "[player_name] (kendine söylenerek) Yemek fiyatlarına zam gelmiş!"
        
    narrator "Geçen hafta aynı yemeği 80 bollcoin yemiştim, bugün ise 110 bollcoin." 
    narrator "Sence bunun sebebi ne?"

    $ cevap = renpy.input("Bu fiyat artışının sebebi nedir?", default="").strip().lower()

    if "enflasyon" in cevap:
        narrator "Doğru! Finansal okuryazarlıkta önemli bir kavram olan {b}enflasyon{/b}, para biriminin satın alma gücünün zamanla azalmasıdır."
    else:
        narrator "Cevabın yanlış. Bu durumun sebebi, para biriminin satın alma gücünün zamanla azalması olan {b}enflasyondur{/b}."
    
    jump day_two_start

# === 2. GÜN: ACİL DURUM KARARLARI ===
label day_two_start:
    $ day_number = 2
    scene oda_bg
    
    narrator "{size=+10}📅 2. Gün: Acil Durum Kararları ve Önceliklendirme{/size}"
    
    jump olay5_telefon_bozulmasi

# Olay 5: Telefonun Bozulması (Acil Durum Fonu)
label olay5_telefon_bozulmasi:
    narrator "{b}Olay 5: Telefonun Bozulması (Acil Durum Fonu){/b}"
    mc "Son ders, telefonum aniden bozuldu. Tamiri 300bl tutuyor. Ne yapmalıyım?"
    narrator "Mevcut paran: [money]bl"
    
    menu:
        "A) Acil Durum Fonu'nu kullan. (300bl) Borçlanmaktan kurtuldun.":
            if money >= 300:
                $ money -= 300
                $ day_cost += 300
                narrator "Acil Durum Fonu'ndan 300₺ harcadın."
                jump olay5_sonuc_a
            else:
                narrator "Yeterli paran yok! Aileden yardım istemen gerekecek."
                jump olay5_sonuc_b
        
        "B) Ailenden rica et.(200bl zarar. Aile içi Finansal Yanlış Anlaşılma.)":
            narrator "Aileden yardım istedin. İtibar kaybı mesajı." 
            jump olay5_sonuc_b
        
        "C) Tamirciye borçlan. (Gelecekte Faizli Borçlanma Riski)":
            narrator "Tamirciye borçlandın. Gelecekte faiz ödeyeceksin!"
            jump olay5_sonuc_c

label olay5_sonuc_a:
    narrator "{b}✅ Acil Durum Fonu Başarısı:{/b} Beklenmedik bir masraf (telefonun bozulması) karşısında borçlanmaktan kaçınmak için fonunu kullandın. Fonun temel amacı budur!"
    jump olay6_kirtasiye

label olay5_sonuc_b:
    narrator "{b}⚠️ Hazırlıksız Yakalanma:{/b} Acil durumlar için kenara para ayırmamış olmak, sizi başkalarına bağımlı veya borçlu kılabilir."
    jump olay6_kirtasiye

label olay5_sonuc_c:
    narrator "{b}⚠️ Borçlanma Riski:{/b} Acil durumlar için kenara para ayırmamış olmak, borçlanmaya ve gelecekte faiz ödemeye yol açar."
    jump olay6_kirtasiye

# Olay 6: Kırtasiyede Önceliklendirme (İhtiyaç vs. İstek)
label olay6_kirtasiye:
    scene kirtasiye_bg
    narrator "{b}Olay 6: Kırtasiyede Önceliklendirme (İhtiyaç vs. İstek){/b}"
    mc "Proje için fotokopi çekmem (İhtiyaç) gerekiyor. Kırtasiyede indirimli kalemler (İstek) gördüm. Para kısıtlı."
    narrator "Mevcut paran: [money]₺"
    
    menu:
        "A) Fotokopiyi çek, kalemi alma. ✔ Önce Zorunlu İhtiyaçları karşıladın. (20bl Fotokopi Gideri)":
            if money >= 20:
                $ money -= 20
                $ day_cost += 20
                narrator "Sadece fotokopiyi çektirdin. 20bl harcadın. Akıllı seçim!"
                jump olay6_sonuc_a
            else:
                narrator "Yeterli paran yok. Önemli fotokopiyi çektiremedin!"
                jump olay6_sonuc_b
        
        "B) Kalemi al, fotokopiyi ertele. ✖":
            narrator "İhtiyacı erteleyip istekleri tercih ettin. Bu riskli bir yaklaşım!"
            jump olay6_sonuc_b

label olay6_sonuc_a:
    narrator "{b}✅ İhtiyaç vs. İstek II: Önceliklendirme{/b}"
    narrator "Fotokopi çekmek (Zorunlu) İhtiyaç, indirimli kalemi almak ise İstektir."
    narrator "Elinizdeki parayı önce zorunlu olan ihtiyaca ayırmak, finansal önceliklendirmede en doğru davranıştır."
    jump olay7_aksam_yemegi

label olay6_sonuc_b:
    narrator "{b}⚠️ Yanlış Önceliklendirme{/b}"
    narrator "İsteği ihtiyaçtan önce tercih etmek, finansal sorunlara yol açabilir."
    jump olay7_aksam_yemegi

# Olay 7: Akşam Yemeği
label olay7_aksam_yemegi:
    scene mutfak_bg
    narrator "{b}Olay 7: Akşam Yemeği: Evde hazırla (0bl) vs. Dışarıdan söyle (105bl){/b}"
    narrator "(Son Dakika Kararları) Zorlu bir günün sonunda bile bütçe disiplinini sürdürmek, finansal tutumunuzun ne kadar sağlam olduğunu gösterir."
    narrator "Harcamalarını kontrol altında tutmak, büyük finansal hedeflere ulaşmanın tek yoludur."
    narrator "Mevcut paran: [money]bl"
    
    menu:
        "A) Evde hazırla (0bl)":
            narrator "Evde yemek hazırladın. Tasarruf ettin!"
            jump game_end
        
        "B) Dışarıdan söyle (105bl)":
            if money >= 105:
                $ money -= 105
                $ day_cost += 105
                narrator "Dışarıdan yemek söyledin. 105bl harcadın."
            else:
                narrator "Yeterli paran yok! Evde yemek yapmak zorundasın."
            jump game_end

# === OYUN SONU ===
label game_end:
    scene intro_bg
    
    narrator "{size=+15}🎮 OYUN SONU - FİNAL DEĞERLENDİRMESİ{/size}"
    
    narrator "💰 Kalan Paran: [money]bl"
    narrator "📊 Başlangıç Parası: 1500bl"
    narrator "💸 Toplam Harcama: [day_cost]bl"
    
    
    if money >= 800:
        scene result_good
        narrator "🏆 {b}Finansal Okuryazarlık Dereceniz: MÜKEMMEL!{/b} 🌟"
        narrator "Harika bir finansal yönetim sergiledin! Paranı akıllıca kullandın ve büyük tasarruf yaptın."
        narrator "İhtiyaç ve istek ayrımını çok iyi yapıyorsun. Böyle devam et!"
        
    elif money >= 400:
        scene result_medium
        narrator "🏆 {b}Finansal Okuryazarlık Dereceniz: İYİ{/b} 💰"
        narrator "İyi bir performans! Çoğu kararında doğru tercihler yaptın."
        narrator "Bazı küçük tasarruflarla daha da iyiye gidebilirsin."
    elif money >= 0:
        scene result_bad
        narrator "🏆 {b}Finansal Okuryazarlık Dereceniz: ORTA{/b} ⚖️"
        narrator "Paranı yönetmede dengeli davrandın ancak bazı gereksiz harcamalar yaptın."
        narrator "İhtiyaç ve istek ayrımına daha fazla dikkat etmelisin."
    else:
        narrator "🏆 {b}Finansal Okuryazarlık Dereceniz: GELİŞTİRİLMELİ{/b} 📚"
        narrator "Çok fazla harcama yaptın ve paran bitti."
        narrator "Bütçe planlaması, önceliklendirme ve tasarruf konularında daha dikkatli olmalısın."
    

    narrator "📚 {b}ÖĞRENDİKLERİN:{/b}"
    narrator "• Bütçe Yönetimi ve Tasarruf"
    narrator "• Acil Durum Fonu'nun Önemi"
    narrator "• İhtiyaç vs. İstek Ayrımı"
    narrator "• Enflasyonun Etkileri"
    narrator "• Finansal Önceliklendirme"
    narrator "Bu bilgilendirme kutucukları, oyuncunun aldığı kararı anında bilimsel bir finansal kavramla ilişkilendirerek oyunun eğitimsel hedefine doğrudan hizmet edecektir."
    narrator "✨ Oyunu oynadığın için teşekkürler!"
    
    return