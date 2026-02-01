char c;
unsigned long previousMillis = 0;
const long interval = 500;
bool ledState = false;

void setup() {
  pinMode(8, OUTPUT);   // LED
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {
    c = Serial.read();
  }

  unsigned long currentMillis = millis();

  if (c == 'S') {   // SLEEPING → BLINK
    if (currentMillis - previousMillis >= interval) {
      previousMillis = currentMillis;
      ledState = !ledState;
      digitalWrite(8, ledState);
    }
  } 
  else {            // AWAKE → OFF
    digitalWrite(8, LOW);
  }
}
