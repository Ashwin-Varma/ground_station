# import csv
# import random
# import time
# import os
# from datetime import datetime

# # Save in same folder as script
# CSV_FILE =  "fcc_data.csv"

# # CSV Header
# HEADER = [
#     "team_id","timestamp", "packet_number","altitude","pressure","temperature", "volatge","gnss_time","gnss_lat","gnss_long","gnss_alt","gnss_sats", "acc_x", "acc_y", "acc_z","pitch","roll","yaw","state"
# ]

# # Write header once if file doesn't exist

# with open(CSV_FILE, "w", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerow(HEADER)

# packet_number = 0

# def fake_row(packet_number):
#     return [
#         datetime.now().isoformat(),                     # timestamp
#         packet_number,                                   # packet_number
#         10,                          # team_id
#         1,                            # sentence_type
#         2,                            # fix_type
#         16,                           # sat_used
#         round(random.uniform(1.90, 2.50), 2),               # hdop
#         round(random.uniform(95.34,95.38), 2),              # alt_msa
#         random.randint(15, 25),                            # sat_count
#         random.randint(1, 10),                            # num_sentences
#         random.randint(1, 10),                            # sentence_no
#         random.randint(1, 32),                            # sat_num
#         random.randint(0, 90),                            # elevation
#         random.randint(0, 360),                           # azimuth
#         random.randint(4,9),                 # snr
#         round(random.uniform(-0.05,0.10), 2),                 # speed
#         round(random.uniform(4.2,5.5), 2),                 # heading
#         random.randint(0, 255),                           # timestamp_millis (1 byte)
#         round(random.uniform(28.60, 28.90), 2),                # temperature
#         round(random.uniform(1008,1011), 2),               # pressure
#         round(random.uniform(220,221), 2),             # altitude
#         round(random.uniform(26.5482, 26.5483), 4),                 # latitude
#         round(random.uniform(80.2276, 80.2277), 4),               # longitude
#         round(random.uniform(-0.5,0.5), 2),               # gyro_x
#         round(random.uniform(-0.5,0.5), 2),               # gyro_y
#         round(random.uniform(-0.5,0.5), 2),               # gyro_z
#         round(random.uniform(-0.05, 0.05), 2),                  # acc_x
#         round(random.uniform(-0.1, 0.25), 2),                  # acc_y
#         round(random.uniform(-0.30, 0.60), 2),                  # acc_z
#         round(random.uniform(2,3), 2),                   # calibration_pct
#         round(random.uniform(-0.5,0.5), 1),                   # angle1
#         round(random.uniform(10,12), 1),                   # angle2
#         round(random.uniform(-30,-20), 1),                   # angle3
#         round(random.uniform(0, 1), 1),                   # angle4
#         1,                             # status_byte
#         random.randint(0, 255),                             # checksum_transmitted
#         random.randint(0, 255),                             # checksum_computed
#         random.choice([0, 1])                               # checksum_match
#     ]
# print(f"📡 Logging forever to {CSV_FILE} every 100 ms... (CTRL+C to stop)")

# try:
#     while True:
#         with open(CSV_FILE, "a", newline="") as f:
#             writer = csv.writer(f)
#             writer.writerow(fake_row(packet_number))
#         packet_number = (packet_number + 1) % 256  # wrap like UINT8
#         time.sleep(0.1)  # 100 ms
# except KeyboardInterrupt:
#     print("\n🛑 Logging stopped.")

import serial
import csv
import time
import sys
from datetime import datetime
import os

# --- CLI ARGUMENTS ---
if len(sys.argv) > 1:
    CSV_FILE = sys.argv[1]
else:
    print("⚠️ No filename received. Using default 'payload_log.csv'")
    CSV_FILE = "payload_log.csv"

# --- CONFIGURATION ---
SERIAL_PORT = 'COM3'
BAUDRATE = 9600

# FCC data format (comma-separated)
HEADER = [
    "team_id", "timestamp", "packet_number", "altitude", "pressure",
    "temperature", "voltage", "gnss_time", "gnss_lat", "gnss_long",
    "gnss_alt", "gnss_sats", "acc_x", "acc_y", "acc_z",
    "pitch", "roll", "yaw", "state"
]

def write_status(status: str):
    """Write current connection status to a text file."""
    with open("payload_status.txt", "w") as f:
        f.write(status)

def main():
    print("🚀 Starting FCC LoRa Data Logger...")
    print(f"Listening on {SERIAL_PORT} @ {BAUDRATE} baud")

    packets_received = 0
    file_exists = os.path.isfile(CSV_FILE)

    # Open CSV in append mode
    with open(CSV_FILE, 'a', newline='') as f:
        writer = csv.writer(f)

        # Write header if file is empty or new
        if not file_exists or os.stat(CSV_FILE).st_size == 0:
            writer.writerow(HEADER)

        while True:
            try:
                ser = serial.Serial(SERIAL_PORT, BAUDRATE, timeout=1)
                print("✅ Serial connection established.")
                write_status("CONNECTED")
                print("\n--- Live Data Log ---")

                while True:
                    raw_line = ser.readline().decode('utf-8', errors='ignore').strip()

                    if not raw_line:
                        continue  # skip empty lines

                    # Split comma-separated values
                    parts = [x.strip() for x in raw_line.split(',')]

                    # Expected 19 values (exactly equal to header length)
                    if len(parts) != len(HEADER):
                        print(f"⚠️ Invalid packet (got {len(parts)} fields): {raw_line}")
                        continue

                    packets_received += 1

                    # Write raw row as received
                    writer.writerow(parts)
                    f.flush()

                    # Console feedback
                    try:
                        team_id = parts[0]
                        pkt_no = parts[2]
                        alt = float(parts[3])
                        lat = float(parts[8])
                        lon = float(parts[9])
                        print(f"✅ PKT #{packets_received:04d} | Team {team_id} | "
                              f"Pkt {pkt_no} | Alt: {alt:.1f} m | Lat: {lat:.5f} | Lon: {lon:.5f}")
                    except Exception:
                        print(f"✅ PKT #{packets_received:04d} | {raw_line}")

            except serial.SerialException as e:
                print(f"❌ Serial Error: {e}")
                write_status("NOT_CONNECTED")
                time.sleep(2)  # retry

            except KeyboardInterrupt:
                print("\n🛑 Logging stopped by user.")
                write_status("NOT_CONNECTED")
                break

            finally:
                if 'ser' in locals() and ser.is_open:
                    ser.close()
                print(f"🔌 Serial port closed. Total packets logged: {packets_received}")

if __name__ == "__main__":
    main()
