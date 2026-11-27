#!/usr/bin/env python3
import sys

current_age = None
smokers = 0
non_smokers = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    age, smoker_status = line.split('\t')
    age = int(age)

    if current_age is None:
        current_age = age

    if age != current_age:
        print(f"{current_age}\t{smokers}\t{non_smokers}")
        current_age = age
        smokers = 0
        non_smokers = 0

    if smoker_status == 'smoker':
        smokers += 1
    else:
        non_smokers += 1

# Print the last group
if current_age is not None:
    print(f"{current_age}\t{smokers}\t{non_smokers}")