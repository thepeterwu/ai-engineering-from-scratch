import time

from datasets import load_dataset

dataset = load_dataset("nyu-mll/glue", "mrpc")
print(dataset["train"][0:4])

dataset = load_dataset("allenai/c4", "en", split="train", streaming=True)

start_time = time.perf_counter()
count = 0

for _ in dataset:

    if time.perf_counter() - start_time >= 10:
        break

    count += 1

print(f"Total rows streamed: {count}")
print(f"Rows per second: {count / 10}")
