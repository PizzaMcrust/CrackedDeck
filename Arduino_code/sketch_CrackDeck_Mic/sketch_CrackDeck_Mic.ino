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

//Audio Timing
unsigned long lastAudio = 0;
const int audioInterval = 1;

#pragma pack(push, 1)
/*header: Syncro Byte
  Cargo: Data
  Tail: End of Frame
*/
struct deckPayload {
  uint8_t audioSample;
  uint8_t buttonState;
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

  //Sends Audio Packet Every 1ms
  if(now - lastAudio >= audioInterval){
    lastAudio = now;

    uint8_t audioSample = analogRead(A0) >> 2;
  }

  char k = keypad.getKey();
  if(k) Serial.write(k), tone(10, 1010, 30);
  
}