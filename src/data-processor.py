# This file has hyphens, which is a naming standard violation for Python
import os

def process_data():
    print("Processing data...")
    return os.listdir(".")

# Adding many lines to make it a large PR
for i in range(500):
   print(f"Adding line {i} to make the PR large as required by the agent's check (400 lines threshold)")
