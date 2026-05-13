#!/usr/bin/env python3

import random
import timeit
from collections import Counter

def generate_numbers():
    return [random.randint(0, 100) for _ in range(1000000)]

def my_count(numbers):
    count_dict = {}
    for num in numbers:
        if num in count_dict:
            count_dict[num] += 1
        else:
            count_dict[num] = 1
    return count_dict

def my_top10(count_dict):
    sorted_items = sorted(count_dict.items(), key=lambda x: x[1], reverse=True)
    return sorted_items[:10]

def main():
    numbers = generate_numbers()
    
    time_my_count = timeit.timeit(lambda: my_count(numbers), number=1)
    print(f"my function: {time_my_count:.7f}")
    
    time_counter = timeit.timeit(lambda: Counter(numbers), number=1)
    print(f"Counter: {time_counter:.7f}")
    
    my_dict = my_count(numbers)
    
    time_my_top = timeit.timeit(lambda: my_top10(my_dict), number=1)
    print(f"my top: {time_my_top:.7f}")
    
    time_counter_top = timeit.timeit(lambda: Counter(numbers).most_common(10), number=1)
    print(f"Counter's top: {time_counter_top:.7f}")

    # print(my_count(numbers))
    # print(dict(Counter(numbers)))

if __name__ == '__main__':
    main()

# ./ex04/benchmark.py