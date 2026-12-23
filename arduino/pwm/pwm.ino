const int pulsePin = 3; // digital pin 3

void setup() {
  pinMode(pulsePin, OUTPUT);
  digitalWrite(pulsePin, LOW);
}

void loop() {
  digitalWrite(pulsePin, HIGH);
  delay(100); //in ms
  digitalWrite(pulsePin, LOW);

  delay(100); //in ms

}
