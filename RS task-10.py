sensor = input("Enter 6-bit sensor data: ")

if sensor == "001100":
    print("Move Forward")

elif sensor[:3].count('1') > sensor[3:].count('1'):
    print("Turn Left")

elif sensor[3:].count('1') > sensor[:3].count('1'):
    print("Turn Right")

elif sensor == "000000":
    print("Stop")

else:
    print("Adjust Position")