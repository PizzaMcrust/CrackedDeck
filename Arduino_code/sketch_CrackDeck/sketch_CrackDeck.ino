#include <Keypad.h>

const byte ROWS = 4, COLS = 4;
const int ledpin = 13;


/*Defines what value gets sent through the serial port according to Row n Col Values*/
char keys[ROWS][COLS] = {
  {'1','2','3','C'},
  {'4','5','6','D'},
  {'7','8','9','B'},
  {'*','0','#','A'}

};

/*Digital Pins on the Hardware*/
byte rowPins[ROWS] = {2,3,4,5};
byte colPins[COLS] = {6,7,8,9};

Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);
int rowTones[ROWS] = {497, 570, 652, 741};
int colTones[COLS] = {1009, 1136, 1277, 1433};

bool buttonPressed = false;

//Audio Timing
unsigned long lastAudioIn = 0;
const int audioInterval = 1;

#pragma pack(push, 1)
/*header: Syncro Byte
  Cargo: Data
  Tail: Error Check(Unnecessary ngl).End of Frame
*/
struct deckPayload {
  uint8_t audioSample;
  uint8_t buttonValue;
};

struct deckPacket{
  uint8_t sof = 0xAA;
  deckPayload payload;
  uint8_t checksum;
  uint8_t eof = 0x0D;
};
#pragma pack(pop)


void setup(){ 
  pinMode(ledpin, OUTPUT);
  digitalWrite(ledpin, HIGH);
  Serial.begin(115200); 

  }
void loop(){
  unsigned long now = millis();
  char k = keypad.getKey();

  if (k){
    int activeRow;
    int activeCol;

    for(int row = 0; row < ROWS; row++){
      for(int col = 0; col < COLS; col++){
        if(keys[row][col] == k) {
          activeRow = rowTones[row];
          activeCol = colTones[col];
          break;
        }
      }
    }
    int deckTone = activeRow + activeCol;

    tone(10, deckTone, 50);
  
  if (now - lastAudioIn >= audioInterval){
    lastAudioIn = now;

    deckPacket packet;

    packet.payload.audioSample = analogRead(A0);
    packet.payload.buttonValue = k ? k : 0;

    packet.checksum = packet.payload.audioSample + packet.payload.buttonValue;

    Serial.write((uint8_t*)&packet, sizeof(deckPacket));
    }
  }
  // if(k) Serial.write(k), tone(10, 1010, 30);
  // Serial.print(k + "\n");
}