# =========================================
#         Traffic Hotspot Analyzer
# =========================================

import matplotlib.pyplot as plt  # library visualisasi
import csv                       # library untuk baca file CSV

class MaritimeIncident:
    def __init__(self, location, time, incident_type, severity):
        self.location = location            # contoh: "Pelabuhan Tanjung Priok"
        self.time = time                    # format: "HH:MM"
        self.incident_type = incident_type  # contoh: "Tabrakan Kapal", "Cuaca Buruk"
        self.severity = severity            # skala 1–5

    def __repr__(self):
        return f"({self.location}, {self.time}, {self.incident_type}, severity={self.severity})"


class TrafficAnalyzer:
    def __init__(self, incidents):
        self.incidents = incidents

    def analyze_time_pattern(self):
        """Analisis waktu paling sering terjadi insiden maritim"""
        time_count = {}
        for inc in self.incidents:  # FOR LOOP
            hour = inc.time.split(":")[0]
            if hour not in time_count:  # IF STATEMENT
                time_count[hour] = 0
            time_count[hour] += 1

        max_hour = max(time_count, key=time_count.get)
        print("\nWaktu Puncak Insiden Maritim:")
        for hour, count in sorted(time_count.items()):
            print(f" - Jam {hour}:00 → {count} insiden")
        print(f"\n>> Waktu puncak insiden terjadi pada jam {max_hour}:00 dengan {time_count[max_hour]} kejadian.\n")

    def analyze_hotspot_location(self):
        """Analisis lokasi paling rawan insiden"""
        loc_count = {}
        for inc in self.incidents:
            loc_count[inc.location] = loc_count.get(inc.location, 0) + 1

        max_loc = max(loc_count, key=loc_count.get)
        print("\nArea Hotspot Maritim:")
        for loc, count in sorted(loc_count.items(), key=lambda x: x[1], reverse=True):
            print(f" - {loc}: {count} insiden")
        print(f"\n>> Lokasi paling rawan adalah '{max_loc}' dengan {loc_count[max_loc]} insiden.\n")

    def show_summary(self):
        """Tampilkan ringkasan seluruh data"""
        print("\nRingkasan Data Insiden Maritim:")
        for inc in self.incidents:
            print(f" - Lokasi: {inc.location} | Waktu: {inc.time} | Jenis: {inc.incident_type} | Tingkat: {inc.severity}")
        print(f"\nTotal insiden tercatat: {len(self.incidents)}\n")

    def visualize_data(self):
        """Visualisasi data insiden maritim menggunakan matplotlib"""
        # Hitung frekuensi per jam
        time_count = {}
        for inc in self.incidents:
            hour = inc.time.split(":")[0]
            time_count[hour] = time_count.get(hour, 0) + 1

        # Hitung frekuensi per lokasi
        loc_count = {}
        for inc in self.incidents:
            loc_count[inc.location] = loc_count.get(inc.location, 0) + 1

        # --- Visualisasi pola waktu ---
        plt.figure(figsize=(12, 5))

        # Grafik 1: Waktu
        plt.subplot(1, 2, 1)
        plt.bar(sorted(time_count.keys()), [time_count[h] for h in sorted(time_count.keys())])
        plt.title("Jumlah Insiden Berdasarkan Jam Kejadian")
        plt.xlabel("Jam")
        plt.ylabel("Jumlah Insiden")

        # Grafik 2: Lokasi
        plt.subplot(1, 2, 2)
        plt.barh(list(loc_count.keys()), list(loc_count.values()))
        plt.title("Jumlah Insiden Berdasarkan Lokasi")
        plt.xlabel("Jumlah Insiden")
        plt.ylabel("Lokasi")

        # Tampilkan grafik
        plt.tight_layout()
        plt.show()
        print("\nVisualisasi data insiden maritim telah ditampilkan.\n")


# =========================================
#      FUNCTION: Data Ingestion (CSV)
# =========================================

def load_data():
    """Memuat data insiden pelayaran dari file CSV"""
    filename = input("Masukkan nama file CSV (misal: insiden_maritim.csv):")
    incidents = []

    try:
        with open(filename, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                location = row["lokasi"]
                time = row["waktu"]
                incident_type = row["jenis_insiden"]
                severity = int(row["tingkat_keparahan"])
                incidents.append(MaritimeIncident(location, time, incident_type, severity))

        print(f"\nData insiden berhasil dimuat dari '{filename}' ({len(incidents)} data).\n")
        return incidents

    except FileNotFoundError:
        print(f"File '{filename}' tidak ditemukan. Pastikan file berada di folder yang sama dengan program ini.\n")
        return []



# =========================================
#      MAIN PROGRAM (Menu While Loop)
# =========================================
def main():
    incidents = load_data()
    analyzer = TrafficAnalyzer(incidents)

    while True:  # WHILE LOOP
        print("=== Traffic Hotspot Analyzer (Maritime Edition) ===")
        print("1. Tampilkan semua data insiden maritim")
        print("2. Analisis pola waktu insiden")
        print("3. Analisis area hotspot insiden")
        print("4. Visualisasi data insiden (matplotlib)")
        print("5. Keluar")
        choice = input("Pilih menu (1-5): ")

        if choice == "1":
            analyzer.show_summary()
        elif choice == "2":
            analyzer.analyze_time_pattern()
        elif choice == "3":
            analyzer.analyze_hotspot_location()
        elif choice == "4":
            analyzer.visualize_data()
        elif choice == "5":
            print("Terima kasih telah menggunakan Traffic Hotspot Analyzer (Maritime Edition)!")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.\n")


# =========================================
#              RUN PROGRAM
# =========================================
if __name__ == "__main__":
    main()
