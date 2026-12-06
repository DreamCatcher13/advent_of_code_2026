from collections import Counter
import math

input_IDs = ""

with open("inputs.txt", encoding="utf-8") as file:
    input_IDs = file.read().splitlines()

most_Frequent = Counter(input_IDs).most_common(3)
frequent_IDs = [int(id) for id, count in most_Frequent]
result = math.prod(frequent_IDs)
print(f"3 most common IDs are {frequent_IDs} and multiplying them gives {result}")

# getting all counted by frequency and taking the last 3
least_Frequent = Counter(input_IDs).most_common()[-3:]
not_frequent_IDs = [int(id) for id, count in least_Frequent]
result2 = math.prod(not_frequent_IDs)
print(f"3 least common IDs are {not_frequent_IDs} and multiplying them gives {result2}")