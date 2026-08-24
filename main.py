import os

# Tanımlamalar
log_dosyasi = "system_audit.log"
tuzak_dosya = "passwords.txt"
tuzaga_basildi_mi = False

print("🪤 [Honeyfile-Trap-Watcher] Sistem logları taranıyor...\n")

# Log dosyasını oku ve analiz et
if os.path.exists(log_dosyasi):
    with open(log_dosyasi, "r", encoding="utf-8") as file:
        for satir in file:
            if tuzak_dosya.lower() in satir.lower():
                print("🚨🚨🚨 [CRITICAL ALARM] TUZAĞA BASILDI! 🚨🚨🚨")
                print(f"📌 Şüpheli Erişim Tespiti: {satir.strip()}")
                print("⚠️ AKSİYON: İzinsiz dosya erişimi, zararlı yazılım (RAT/Trojan) veya yetkisiz kullanıcı tespiti! Cihazı incelemeye alın.\n")
                tuzaga_basildi_mi = True
                break

    if not tuzaga_basildi_mi:
        print("✅ Sistem temiz. Tuzağa düşen şüpheli bir erişim tespit edilmedi.")
else:
    print(f"❌ HATA: '{log_dosyasi}' dosyası bulunamadı.")

print("\n🔍 Tarama tamamlandı.")
