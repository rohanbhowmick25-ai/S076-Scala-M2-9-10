import os

# Tell PySpark which Python interpreter to use
python_path = r"C:\Users\mvlui\Documents\Rohan Bhowmick\PySparkWordCount\.venv\Scripts\python.exe"

os.environ["PYSPARK_PYTHON"] = python_path
os.environ["PYSPARK_DRIVER_PYTHON"] = python_path

from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder \
    .appName("WordCount") \
    .master("local[*]") \
    .getOrCreate()

# Get Spark Context
sc = spark.sparkContext

# Read input file
text_file = sc.textFile("input.txt")

# Count frequency of each word
word_counts = (
    text_file
    .flatMap(lambda line: line.split())
    .map(lambda word: (word, 1))
    .reduceByKey(lambda a, b: a + b)
)

# Display results
print("\nWord Frequency:")
print("----------------")

for word, count in sorted(word_counts.collect()):
    print(word, ":", count)

# Stop Spark
spark.stop()
