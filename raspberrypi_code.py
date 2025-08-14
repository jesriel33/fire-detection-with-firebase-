# from flask import Flask, render_template
import RPi.GPIO as GPIO
import time
import pyrebase


Config = {
  "apiKey": "STGSNLJWnr9IbZRxzpcMPelqXl3XR4QKWBVmGgpb",
  "authDomain": "u-lert.firebaseapp.com",
  "projectId": "u-lert",
  "databaseURL": "https://u-lert-default-rtdb.firebaseio.com",
  "storageBucket": "u-lert.appspot.com",
};

firebase=pyrebase.initialize_app(Config)
db=firebase.database()


# Set up GPIO
flame_sensor_pin = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(flame_sensor_pin, GPIO.IN)
try:
    while True:
        if GPIO.input(flame_sensor_pin) == 0:  # 0 indicates flame detected
            print("Flame detected!")
            # Log the flame detection to Firebase
            data={
              "Status":'Flame detected!'
            }
    
            db.child("FIRE").child("1-set").set(data)
            db.child("FIRE").child("2-push").push(data)
            time.sleep(0.5) 
          
        else:
            print("No flame detected.")
            data={
              "Status":'No flame detected!'
            }

            db.child("FIRE").child("1-set").set(data)
        
        time.sleep(0.5)  # Wait half a second before checking again

except KeyboardInterrupt:
    print("Program stopped by User")

finally:
    GPIO.cleanup()