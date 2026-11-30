#!/usr/bin/env python3
import sys

current_age = None
smokers = 0
non_smokers = 0

def processValues(current_age, smokers, non_smokers):
    if(current_age == None):
        return
    print(f"{current_age}\t{smokers}\t{non_smokers}")


for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    age, smoker_status, cancer_status = line.split('\t')
    age = int(age)
    smoker_status = int(smoker_status)


    if age != current_age:
        processValues(current_age, smokers, non_smokers)
        current_age = age
        smokers = 0
        non_smokers = 0

    if smoker_status == 1:
        smokers += 1
    else:
        non_smokers += 1

# Print the last group
if current_age is not None:
    print(f"{current_age}\t{smokers}\t{non_smokers}")