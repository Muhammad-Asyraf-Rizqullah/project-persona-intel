import requests
import json
import time

def abyss_crawler():
    print("\n" + "="*85)
    print("   PERSONA INTEL - THE ABYSS (WAYBACK & DEEP ARCHIVE MODE)")
    print("="*85)
    
    target = input("[?] Masukkan Nama Lengkap Target: ")
    print(f"\n[*] Mengaktifkan protokol pencarian arsip sejarah digital...")

    # 1. WAYBACK MACHINE DISCOVERY (Mencari di masa lalu)
    # Kita mencari apakah nama tersebut pernah muncul di website sekolah (sch.id) tahun-tahun sebelumnya
    print("\n[!] Mencari di Arsip Internet (Wayback Machine)...")
    wayback_url = f"http://web.archive.org/cdx/search/cdx?url=*.sch.id/*&output=json&collapse=urlkey&filter=original:.*{target.replace(' ', '.*')}.*"
    
    try:
        response = requests.get(wayback_url, timeout=30)
        if response.status_code == 200:
            data = response.json()
            if len(data) > 1:
                print(f"  [+] Ditemukan {len(data)-1} jejak di arsip sekolah masa lalu!")
                for entry in data[1:6]: # Tampilkan 5 teratas
                    timestamp = entry[1]
                    original_url = entry[2]
                    print(f"      - Terdeteksi pada: {timestamp}")
                    print(f"        Lihat di: https://web.archive.org/web/{timestamp}/{original_url}")
            else:
                print("  [-] Tidak ada jejak di arsip Wayback Machine.")
        else:
            print("  [-] Server arsip tidak merespons.")
    except Exception as e:
        print(f"  [x] Error Wayback: {e}")

    # 2. DEEP GOOGLE DORKING (TARGETED FILE METADATA)
    # Mencari file yang secara spesifik berisi "Isi" dari Database Pendidikan
    print("\n[!] Mencari Metadata Database (Excel/PDF)...")
    
    # Query ini menargetkan kolom yang biasanya ada di file Excel Guru/Admin
    deep_queries = [
        f"\"{target}\" \"Tempat Lahir\" \"Tanggal Lahir\"",
        f"\"{target}\" \"NISN\" \"Nama Ibu\"",
        f"\"{target}\" site:docs.google.com \"daftar nilai\" OR \"biodata\"",
        f"\"{target}\" inurl:pendaftaran OR inurl:ppdb OR inurl:siswa",
        f"\"{target}\" site:siasn.bkd.go.id OR site:pddikti.kemdikbud.go.id"
    ]

    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'}

    for q in deep_queries:
        search_url = f"https://www.google.com/search?q={q}"
        print(f"\n[*] Query: {q}")
        try:
            time.sleep(10) # Jeda sangat lama untuk Deep Scan
            res = requests.get(search_url, headers=headers)
            # Analisis manual link yang muncul di terminal (kita tampilkan URL mentahnya)
            if "Gagal" not in res.text:
                print("  [+] Sektor Aktif. Silakan cek manual link hasil query di atas.")
        except:
            print("  [x] Sektor terblokir.")

    print("\n" + "="*85)
    print("[FINAL ANALYSYS]")
    print("1. Jika hasil Wayback muncul, itu adalah 'Emas'. Itu data yang sudah dihapus tapi tertangkap kamera sejarah.")
    print("2. Jika Google Docs muncul, itu adalah 'Leak'. Data tersebut sedang terbuka secara publik.")
    print("3. Jika tetap kosong, target adalah 'Digital Ghost'. Tidak ada data administratif yang bocor.")

if __name__ == "__main__":
    abyss_crawler()