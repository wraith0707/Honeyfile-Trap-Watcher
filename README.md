# 🪤 Honeyfile Trap Watcher / Bal Tuzağı İzleyici

[English](#english) | [Türkçe](#türkçe)

---

## English

### 📌 Overview
**Honeyfile Trap Watcher** is a lightweight Python-based log monitoring tool designed for cyber defense and threat detection. It scans system logs for unauthorized access to decoy files (honeyfiles / canary files) like `passwords.txt`. If an intruder or malware (RAT, Trojan, etc.) accesses the trap file, the script triggers an immediate critical security alarm.

### ✨ Key Features
* **Case-Insensitive Detection:** Captures file accesses regardless of uppercase or lowercase letters (e.g., `PASSWORDS.TXT`, `Passwords.txt`).
* **Memory Efficient:** Processes log files line-by-line using Python generators, ensuring low memory usage even for huge log files.
* **Resilient File Handling:** Uses `errors="ignore"` encoding handling to prevent crashes from corrupted log characters or non-UTF8 strings.
* **Immediate Alerting:** Halts on the first detected incident to provide instant feedback for Security Operations Center (SOC) analysts or automated playbooks.

### 🚀 Getting Started

#### Prerequisites
* Python 3.6 or higher installed on your system.

#### Usage
1. Clone or download the repository:
   ```bash
   git clone https://github.com/your-username/honeyfile-trap-watcher.git
   cd honeyfile-trap-watcher
   ```
2. Ensure your target log file (`system_audit.log`) is in the same directory (or update the `log_dosyasi` variable path in the script).
3. Run the script:
   ```bash
   python main.py
   ```

### ⚙️ Configuration
You can easily modify the script variables to fit your environment:
```python
log_dosyasi = "system_audit.log"  # Path to your log file
tuzak_dosya = "passwords.txt"     # Name of your decoy honeyfile
```

---

## Türkçe

### 📌 Genel Bakış
**Honeyfile Trap Watcher**, siber savunma ve tehdit tespiti için tasarlanmış hafif sıklet bir Python log izleme aracıdır. Sistem loglarını tarayarak `passwords.txt` gibi sahte tuzak dosyalara (honeyfile / canar dosya) yapılan yetkisiz erişimleri tespit eder. Saldırgan veya zararlı yazılım (RAT, Trojan vb.) tuzağa düştüğünde anında kritik güvenlik alarmı üretir.

### ✨ Öne Çıkan Özellikler
* **Büyük/Küçük Harf Duyarsızlık:** Dosya erişimlerini büyük/küçük harf fark etmeksizin yakalar (Örn: `PASSWORDS.TXT`, `Passwords.txt`).
* **Düşük Bellek Kullanımı:** Log dosyalarını satır satır işleyerek büyük boyutlu dosyalarda bile sistemi yormaz.
* **Hata Toleranslı Dosya Okuma:** `errors="ignore"` parametresi sayesinde bozuk karakterli log satırlarında programın çökmesini engeller.
* **Hızlı Alarm Üretimi:** İlk şüpheli tespitte durarak SOC analistlerine veya otomatik müdahale mekanizmalarına anında bildirim sağlar.

### 🚀 Başlangıç

#### Gereksinimler
* Sisteminizde yüklü Python 3.6 veya üzeri bir sürüm.

#### Kullanım
1. Projeyi klonlayın veya indirin:
   ```bash
   git clone https://github.com/kullanici-adi/honeyfile-trap-watcher.git
   cd honeyfile-trap-watcher
   ```
2. Hedef log dosyanızın (`system_audit.log`) aynı dizinde olduğundan emin olun (veya koddaki `log_dosyasi` değişkenine tam yolu verin).
3. Scripti çalıştırın:
   ```bash
   python main.py
   ```

### ⚙️ Yapılandırma
Betik içerisindeki değişkenleri kendi ortamınıza göre kolayca düzenleyebilirsiniz:
```python
log_dosyasi = "system_audit.log"  # İzlenecek log dosyasının yolu
tuzak_dosya = "passwords.txt"     # Tuzak (honeyfile) dosya adı
