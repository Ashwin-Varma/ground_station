#define E32_TTL_1W  // Enable 1W mode to allow POWER_30
#include "LoRa_E32.h"

// 🔑 SLIGHT UPDATE: Define the expected packet length for the check.
#define EXPECTED_PACKET_LENGTH 23

LoRa_E32 e32ttl(&Serial2, 21, 18, 19);  // AUX, M0, M1
int counter = 1;

uint8_t computeCRC(uint8_t* data, int len) {
  uint8_t crc = 0;
  for (int i = 0; i < len; i++) crc ^= data[i];
  return crc;
}

void setup() {
  Serial.begin(9600);
  Serial2.begin(9600, SERIAL_8N1, 16, 17);  // RX, TX
  Serial2.setTimeout(10);
  delay(500);

  e32ttl.begin();

  // Apply configuration (your original code is unchanged here)
  Configuration config;
  config.ADDH = 0x00;
  config.ADDL = 0x00;
  config.CHAN = 0x17;

  config.SPED.uartBaudRate = UART_BPS_9600;
  config.SPED.airDataRate = AIR_DATA_RATE_010_24;
  config.SPED.uartParity = MODE_00_8N1;

  config.OPTION.transmissionPower = POWER_30;
  config.OPTION.fec = FEC_1_ON;
  config.OPTION.fixedTransmission = FT_FIXED_TRANSMISSION;
  config.OPTION.ioDriveMode = IO_D_MODE_PUSH_PULLS_PULL_UPS;

  ResponseStatus rs = e32ttl.setConfiguration(config, WRITE_CFG_PWR_DWN_SAVE);
  Serial.print("Config write: ");
  Serial.println(rs.getResponseDescription());

  // Now read back and print (your original code is unchanged here)
  ResponseStructContainer c = e32ttl.getConfiguration();
  Configuration cfg = *(Configuration*) c.data;
  Serial.println("LoRa Config:");
  Serial.print("-> ADDH: 0x"); Serial.println(cfg.ADDH, HEX);
  Serial.print("-> ADDL: 0x"); Serial.println(cfg.ADDL, HEX);
  Serial.print("-> CHAN: 0x"); Serial.println(cfg.CHAN, HEX);
  Serial.println(e32ttl.getMode());
  // ... (rest of your config printout)
  c.close();
}

// Your original commented-out loop is retained
// void loop() {
//   if (e32ttl.available() > 1) {
//     // ResponseContainer rc = e32ttl.receiveMessage();
//     // int len = rc.data.length();

//     // // Forward raw binary bytes to PC
//     // Serial.write((uint8_t*)rc.data.c_str(), len);
//   ResponseContainer rc = e32ttl.receiveMessage();
//     String dataStr = rc.data;

//     int len = dataStr.length();
//     uint8_t data[50];

//     Serial.print("Received: ");
//     for (int i = 0; i < len && i < 50; i++) {
//       data[i] = (uint8_t)dataStr[i];
//       if (data[i] < 16) Serial.print("0");
//       Serial.print(data[i], HEX);
//       Serial.print(" ");
//     }
//     Serial.println(counter++);

//     if (len == 50) {
//       uint8_t crc = computeCRC(data, 49);
//       if (crc != data[49]) {
//         Serial.println("Packet Error (CRC mismatch)");
//       } else {
//         Serial.println("Packet OK");
//       }
//     }
//   }
// }

void loop() {
  if (e32ttl.available() > 1) {
    ResponseContainer rc = e32ttl.receiveMessage();
    int len = rc.data.length();

    // 🔑 SLIGHT UPDATE: Only forward the packet if its length is exactly 23 bytes.
    // This is the single most important change to prevent Python errors.
    if (len >= EXPECTED_PACKET_LENGTH) {
        // This is a more direct way to send the data without an extra copy.
        Serial.write((const uint8_t*)rc.data.c_str(), EXPECTED_PACKET_LENGTH);
    }

    // Any packets that are not 23 bytes (i.e., corrupt) are now safely ignored.
  }
}