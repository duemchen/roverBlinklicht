# Complete project details at https://RandomNerdTutorials.com/micropython-mqtt-publish-ds18b10-esp32-esp8266/

import time
from umqttsimple import MQTTClient
import ubinascii
import machine
import micropython
import network
import esp
from machine import Pin
#import onewire
#import ds18x20

esp.osdebug(None)
import gc

gc.collect()

led = Pin(23, Pin.OUT)
rel1 = Pin(16, Pin.OUT)
rel2 = Pin(17, Pin.OUT)

ssid = 'rheinsberg.mesh'
password = '1234567899'
mqtt_server = '192.168.10.51'

client_id = ubinascii.hexlify(machine.unique_id())

topic_pub_temp = b'rover/blink'
topic_sub = b'rover/blinklicht'

last_message = 0
message_interval = 60

station = network.WLAN(network.STA_IF)

# WLAN-Interface sauber zurücksetzen (verhindert "Internal State Error" nach Soft-Resets)
print('Reset WLAN...')
station.active(False)
time.sleep(0.5)
station.active(True)
time.sleep(0.5)

if not station.isconnected():
    print('Verbinde mit WLAN...')
    station.connect(ssid, password)

    # Timeout einbauen, damit die Schleife nicht unendlich blockiert
    timeout = 15
    while not station.isconnected() and timeout > 0:
        time.sleep(1)
        timeout -= 1

if station.isconnected():
    print('Connection successful:', station.ifconfig())
else:
    print('WLAN-Verbindung fehlgeschlagen!')
    # Optional: Hard-Reset des Boards bei komplettem Hänger
    # machine.reset()print('Connection successful')



def blinkerEin():
    blinkerAus()
    time.sleep(2)
    print('BlinkerEin')
    rel1.value(True)
    time.sleep(1)
    rel2.value(True)
    time.sleep(0.2)
    rel2.value(False)

def blinkerAus():
    print('BlinkerAus')
    rel1.value(False)
    rel2.value(False)

def sub_cb(topic, msg):
    print((topic, msg))
    # if topic == b'rover/blinkonoff' and msg == b'received':    print('ESP received hello message')
    xtopic = topic.decode('utf-8')
    nachricht = msg.decode('utf-8')
    if (topic == topic_sub):
        print(nachricht)
        if nachricht == '1':
            blinkerEin()
        else:
            blinkerAus()


def connect_mqtt():
    global client_id, mqtt_server
    client = MQTTClient(client_id, mqtt_server)
    client.set_callback(sub_cb)
    # client = MQTTClient(client_id, mqtt_server, user=your_username, password=your_password)
    client.connect()
    print(topic_sub)
    client.subscribe(topic_sub)
    print('Connected to %s MQTT broker' % (mqtt_server))
    return client


def restart_and_reconnect():
    print('Failed to connect to MQTT broker. Reconnecting...')
    time.sleep(10)
    machine.reset()


def read_sensor():
    return ('Blinker-Lebenszeichen')


try:
    client = connect_mqtt()
except OSError as e:
    restart_and_reconnect()

while True:
    try:
        client.check_msg()
        if (time.time() - last_message) > message_interval:
            temp = read_sensor()
            print(temp)
            client.publish(topic_pub_temp, temp)
            last_message = time.time()
    except OSError as e:
        restart_and_reconnect()
