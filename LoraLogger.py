import serial
import struct
import csv
import time
import sys
from datetime import datetime

if len(sys.argv) > 1:
    CSV_FILE = sys.argv[1]
    ffile = sys.argv[2]
else:
    print("No filename received.")
    CSV_FILE = "payload_log.csv"
    
# --- Configuration ---
SERIAL_PORT = 'COM3' 
BAUDRATE = 9600

# 🔑 This format exactly matches your transmitter's 23-byte packet
PACKET_FORMAT = '<BBHffBBBBBBBBBBB'
PACKET_SIZE = 23
SYNC_BYTES = [0xFF, 0xFF]

def write_status(status):
    with open("payload_status.txt","w") as f:
        f.write(status)

def main():
    print("🚀 Starting Robust LoRa Logger...")
    print(f"Listening for {PACKET_SIZE}-byte packets on {SERIAL_PORT}")

    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        header = [
            "timestamp", "sync_1", "sync_2", "bmp_alt", "latitude", "longitude",
            "temperature", "pressure", "aqi", 
            "acc_x", "acc_y", "acc_z", "yaw", "pitch", "roll", 
            "drift", "eop"
        ]
        writer.writerow(header)
        packets_received = 0
        while(1):
            try:
                ser = serial.Serial(SERIAL_PORT, BAUDRATE, timeout=1)
                print("✅ Connection successful!")
                write_status("CONNECTED")
                print("\n--- Live Data Log ---")

                while True:
                    # Find the start of a packet by looking for sync bytes
                    if ser.read(1) == bytes([SYNC_BYTES[0]]) and ser.read(1) == bytes([SYNC_BYTES[1]]):
                        
                        # Read the rest of the packet from the serial port
                        packet_data = ser.read(PACKET_SIZE - 2)
                        
                        if len(packet_data) == PACKET_SIZE - 2:
                            full_packet = bytes(SYNC_BYTES) + packet_data
                            
                            try:
                                # Unpack the raw binary data into Python types
                                data = struct.unpack(PACKET_FORMAT, full_packet)
                                packets_received += 1
                                
                                # A clean output for live monitoring
                                alt, lat, lon = data[2], data[3], data[4]
                                print(f"✅ RX PKT #{packets_received:04d} | Alt: {alt:4d}m | Lat: {lat:7.4f} | Lon: {lon:8.4f}")

                                # Log the complete data row to the CSV file
                                timestamp = datetime.now().isoformat()
                                writer.writerow([timestamp] + list(data))
                                f.flush() # Write to disk immediately

                            except struct.error:
                                print("❌ Corrupt packet received (should be rare).")
                                
            except serial.SerialException as e:
                print(f"❌ Serial Error: {e}")
                write_status("NOT_CONNECTED")

            except KeyboardInterrupt:
                print("\n🛑 Logger stopped by user.")
                write_status("NOT_CONNECTED")
            finally:
                if 'ser' in locals() and ser.is_open:
                    ser.close()
                print(f"🔌 Serial port closed. Total packets logged: {packets_received}")

if __name__ == "__main__":
    main()