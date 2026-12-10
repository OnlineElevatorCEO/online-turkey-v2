# ELIF Yerel Görev Defteri

**Dosya:** `local_todo/index.html`. Mevcut React ürün ekranına, diğer modüllere ve korumalı fabrika klasörlerine dokunulmadı.

## Uygulama

Tek HTML dosyasında Türkçe, çevrimdışı kullanılabilen yapılacaklar uygulaması:
- Yeni görev ekleme ve uzunluk sınırı
- Tamamlandı/bekleyen durumlarını değiştirme
- Tek tek silme, tamamlananları toplu temizleme
- Tümü / Bekleyen / Tamamlanan filtreleri ve sayılar
- Tarayıcı yerel depolaması (`localStorage`) ve aynı kökenden sekmeler arasında `storage` güncellemesi
- Yerel depolamaya erişilemiyorsa kullanıcıya açıklayıcı hata mesajı
- Görev metinlerini `textContent` ile yerleştirme; ağ isteği veya kod yürütme yetkisi yok

## Kullanım

`local_todo/index.html` dosyasını tarayıcıda açın. Bazı tarayıcılar `file://` üzerinden localStorage işlemlerini kısıtlayabilir. Güvenilir statik bir kökende yayımlanırsa depolama o tarayıcı/köken için kalıcıdır.

**Önemli:** localStorage sunucu yedeği değildir; farklı tarayıcı, cihaz, gizli pencere ve silinen tarayıcı verileri arasında paylaşılmaz. Uygulama GitHub Issue/PR görevlerini otomatik senkronize etmez ve Antigravity/Cursor ajanlarını çalıştırmaz.

## İnceleme

Geliştirme ayrı dalda ve taslak PR kapsamındadır. Tarayıcı uçtan uca doğrulaması ve yayın henüz yapılmadı; `main` değiştirilmedi.
