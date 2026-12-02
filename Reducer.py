#!/usr/bin/env python3
import sys

current_age = None
smokers = 0
non_smokers = 0
cancers = 0
non_cancers = 0
print("age\ts\tns\tc\tnc\tpcp")
def processValues(current_age, smokers, non_smokers, cancers, non_cancers):
    if(current_age == None):
        return
    ppos_pred = ((cancers)/(cancers+non_cancers))*100
    print(f"{current_age}\t{smokers}\t{non_smokers}\t{cancers}\t{non_cancers}\t{int(ppos_pred)}")


for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    age, smoker_status, cancer_status = line.split('\t')
    age = int(age)
    smoker_status = int(smoker_status)
    cancer_status = int(cancer_status)


    if age != current_age:
        processValues(current_age, smokers, non_smokers, cancers, non_cancers)
        current_age = age
        smokers = 0
        non_smokers = 0
        cancers = 0
        non_cancers = 0

    if smoker_status == 1:
        smokers += 1
    else:
        non_smokers += 1
    if cancer_status == 1:
        cancers += 1
    else:
        non_cancers += 1

# Print the last group
processValues(current_age, smokers, non_smokers, cancers, non_cancers)
