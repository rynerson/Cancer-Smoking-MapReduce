#!/usr/bin/env python3
import sys
import csv
#Read the input
reader = csv.reader(sys.stdin, delimiter=',')
for row in reader:
    #Extract the age, smoking, and cancer details for the patient
    age = row[0].strip()
    smoking = row[1].strip()
    cancer = row[7].strip()
    #Print the mapping
    print(f"{age}\t{smoking}\t{cancer}")