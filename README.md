# 🪤 Honeyfile Trap Watcher (Canary File Detection)

![Python Version](https://img.shields.io/badge/python-3.x-blue.svg) 
![Category](https://img.shields.io/badge/category-Blue%20Team-green.svg) 
![Security](https://img.shields.io/badge/technique-Deception%20Technology-red.svg)

---

## 🇹🇷 Türkçe Açıklama

**Honeyfile Trap Watcher**, siber güvenlikte aktif savunma (**Deception Technology**) yöntemlerinden biri olan **Honeyfile (Tuzak Dosya / Canary File)** tekniğini uygulayan hafif (lightweight) bir Python otomasyon aracıdır.

Sisteme sızan zararlı yazılımların (Trojan, RAT, Ransomware), yetkisiz kullanıcıların veya izinsiz takılan USB cihazlarının bilgi toplama (reconnaissance) aşamasında ilk hedef alacağı sahte `passwords.txt` dosyasına erişim sağlandığında, sistem loglarını analiz ederek durumu anında tespit eder ve SOC analistine alarm üretir.

### 🛠️ Çalışma Mantığı
1. **Tuzak Konuşlandırma:** Sistem içerisinde saldırganların ilk hedef alacağı sahte bir `passwords.txt` dosyası bırakılır.
2. **Log Analizi:** Script, `system_audit.log` dosyasını satır satır tarar ve `case-insensitive` (büyük/küçük harf duyarsız) arama yapar.
3. **Erken Uyarı & Tespit:** Log satırlarında tuzak dosyanın adı geçtiği an tespit yapılarak kritikal seviyede olay müdahale alarmı basılır.

### 🚀 Kullanım
Projeyi klonlayın ve çalıştırın:
```bash
git clone https://github.com/kullanici-adi/Honeyfile-Trap-Watcher.git
cd Honeyfile-Trap-Watcher
python main.py
```

---

## 🇬🇧 English Description

**Honeyfile Trap Watcher** is a lightweight Python automation tool that implements the **Honeyfile (Canary File)** technique, an active defense method (**Deception Technology**) in cybersecurity.

When malware (Trojan, RAT, Ransomware), unauthorized users, or rogue USB devices attempt to access the fake `passwords.txt` file during their reconnaissance stage, this script analyzes the system audit logs with case-insensitive matching, detects the unauthorized access instantly, and triggers a critical incident response alert for SOC analysts.

### 🛠️ How It Works
1. **Deploying the Trap:** A fake `passwords.txt` file is placed in the system as bait.
2. **Log Analysis:** The script scans the `system_audit.log` line by line using case-insensitive comparison.
3. **Early Detection & Alerting:** The moment the canary file name appears in the log entries, a critical incident alert is raised.

### 🚀 Usage
Clone the repository and run:
```bash
git clone https://github.com/your-username/Honeyfile-Trap-Watcher.git
cd Honeyfile-Trap-Watcher
python main.py
```

---

## 📁 Repository Structure / Repo Yapısı

* **`main.py`**: The core detection script / Ana tespit betiği.
* **`passwords.txt`**: The trap (honeyfile) used as bait / Yem olarak kullanılan tuzak dosya.
* **`system_audit.log`**: Simulated audit log file containing suspicious activity / Şüpheli erişim kaydı içeren simüle log dosyası.
* **`README.md`**: Project documentation / Proje dokümantasyonu.
