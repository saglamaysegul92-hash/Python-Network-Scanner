# 🛡️ Python Network Scanner

Merhaba! 👋

Bu projeyi Python kullanarak geliştirdim. Amacım, daha önce ayrı ayrı üzerinde çalıştığım Ping Scanner ve Port Scanner uygulamalarını tek bir programda birleştirmekti.

Bu çalışma sayesinde Python ile ağ keşfi, cihaz erişilebilirliği ve TCP port kontrolü konularında öğrendiklerimi uygulama fırsatı buldum.

## 🚀 Proje Neler Yapıyor?

- Belirlenen IP aralığındaki cihazları kontrol ediyor.
- Ping Scan ile cihazların erişilebilir olup olmadığını gösteriyor.
- TCP Port Scan ile belirlenen portları kontrol ediyor.
- Açık portları listeliyor.
- Tarama sonunda sonuçları özetliyor.

## 🛠️ Kullandığım Teknolojiler

- Python
- Socket
- Subprocess
- IP Address
- Platform
- Datetime

## 🔍 Kontrol Edilen Portlar

| Port | Kullanım Alanı |
|---|---|
| 22 | SSH |
| 23 | Telnet |
| 53 | DNS |
| 80 | HTTP |
| 443 | HTTPS |
| 445 | SMB |
| 3389 | RDP |
| 8080 | HTTP Alternate |

## ⚙️ Nasıl Çalıştırılır?

Öncelikle bilgisayarınızda Python 3 kurulu olmalıdır.

Proje dosyasını indirdikten sonra terminali açıp aşağıdaki komutu çalıştırabilirsiniz:

```bash
python network_scanner.py
```

Ardından başlangıç ve bitiş IP adreslerini girerek taramayı başlatabilirsiniz.

## 📚 Bu Projeyle Neler Öğrendim?

Bu projeyi geliştirirken Python'da socket kullanımı, IP adreslerinin kontrol edilmesi, ping komutuyla cihaz erişilebilirliğinin incelenmesi ve TCP portlarının kontrol edilmesi konularında pratik yaptım.

Ayrıca daha önce ayrı geliştirdiğim iki uygulamayı bir araya getirerek mevcut kodları geliştirme ve birleştirme deneyimi kazandım.

## ⚠️ Kullanım Notu

Bu araç yalnızca kendi ağınızda veya tarama izniniz bulunan sistemlerde kullanılmalıdır.

## 🌱 Geliştirmeye Devam Ediyorum!

Bu proje, siber güvenlik ve ağ teknolojileri alanında kendimi geliştirmek için yaptığım çalışmalardan biridir. İlerleyen süreçte yeni özellikler ekleyerek geliştirmeyi hedefliyorum.
