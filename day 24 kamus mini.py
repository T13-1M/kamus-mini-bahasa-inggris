import requests
import os

def cari_arti_online(kata):
    """Fungsi untuk mencari arti kata menggunakan API."""
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{kata}"
    
    try:
        respons = requests.get(url)
        
        if respons.status_code == 200:
            data = respons.json()
            
            arti = data[0]['meanings'][0]['definitions'][0]['definition']
            print(f"\nArti dari '{kata}': {arti}")
        else:
            print(f"\nWaduh, kata '{kata}' tidak ditemukan atau terjadi kesalahan.")
            
    except requests.exceptions.RequestException:
        print("\nKoneksi internet bermasalah. Gagal menghubungi API.")

while True:
    os.system("cls" if os.name == 'nt' else 'clear')
    
    print("--- KAMUS ONLINE (Powered by API) ---")
    print("Ketik 'keluar' untuk berhenti.")
    
    kata_input = input("Masukkan kata dalam Bahasa Inggris yang ingin dicari: ").lower()
    
    if kata_input == 'keluar':
        print("Terima kasih!")
        break
        
    cari_arti_online(kata_input)
    
    input("\nTekan Enter untuk mencari lagi...")