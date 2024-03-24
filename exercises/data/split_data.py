import os
import sys

c = 0
with open("data.csv", "r") as filein:
    for l in filein.readlines():
        tmp = l.strip().split(",")
        if tmp[0] == "patient":
            continue
        c += 1
        if c < 90:
            continue
        if c == 100:
            break
        print(f"# Patient: {tmp[0]}")
        if tmp[1] == '1':
            print(f"Age group: <50")
        elif tmp[1] == '2':
            print(f"Age group: 50-64")
        elif tmp[1] == '3':
            print(f"Age group: >64")
        if tmp[2] == '0':
            print(f"Gender: Female")
        elif tmp[2] == '1':
            print(f"Gender: Male")
        print(f"Hospitalization length (days): {tmp[17]}")
        print(f"Pre-infection 25(OH)D level (ng/mL): {tmp[18]}")
        print(f"Date of 25(OH)D test: {tmp[7]}")
        print(f"Predicted monthly mean 25(OH)D level at the measure date: {tmp[22]}")
        if tmp[4] == '0':
            print(f"Maximal degree of severity during hospitalization: Mild")
        elif tmp[4] == '1':
            print(f"Maximal degree of severity during hospitalization: Moderate")
        elif tmp[4] == '2':
            print(f"Maximal degree of severity during hospitalization: Severe")
        elif tmp[4] == '3':
            print(f"Maximal degree of severity during hospitalization: Critical")
