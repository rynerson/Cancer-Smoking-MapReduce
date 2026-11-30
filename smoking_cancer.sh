#!/bin/bash
set -e

# Step 1: Create the HDFS input directory
hdfs dfs -mkdir -p /user/student/smoking_cancer/input

# Step 2: Upload the dataset
hdfs dfs -put -f The_Cancer_data_1500_V2.csv /user/student/smoking_cancer/input/

# Step 3: Remove the previous output directories
hdfs dfs -rm -r -f /user/student/smoking_cancer/output
rm -rf smoking_cancer_output

# Step 4: Run Hadoop Streaming
hadoop jar /home/student/hadoop-3.5.0/share/hadoop/tools/lib/hadoop-streaming-3.5.0.jar \
  -D mapreduce.job.reduces=1 \
  -files mapper.py,Reducer.py \
  -mapper "python3 mapper.py" \
  -reducer "python3 Reducer.py" \
  -input /user/student/smoking_cancer/input/The_Cancer_data_1500_V2.csv \
  -output /user/student/smoking_cancer/output

# Step 5: Download and display the results
hdfs dfs -get /user/student/smoking_cancer/output smoking_cancer_output
cat smoking_cancer_output/part-00000