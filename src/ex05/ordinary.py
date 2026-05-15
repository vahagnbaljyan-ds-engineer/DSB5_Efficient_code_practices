#!/usr/bin/env python3

import sys
import resource

def read_all_lines(filepath):
    with open(filepath, 'r') as f:
        return f.readlines()

def main():
    if len(sys.argv) != 2:
        raise Exception("Usage: ./ordinary.py <filepath>")
    
    usage_start = resource.getrusage(resource.RUSAGE_SELF)
    
    lines = read_all_lines(sys.argv[1])
    
    for line in lines:
        pass
    
    usage_end = resource.getrusage(resource.RUSAGE_SELF)
    
    memory_gb = usage_end.ru_maxrss / 1024 / 1024
    cpu_time = (usage_end.ru_utime + usage_end.ru_stime) - (usage_start.ru_utime + usage_start.ru_stime)
    
    print(f"Peak Memory Usage = {memory_gb:.3f} GB")
    print(f"User Mode Time + System Mode Time = {cpu_time:.2f}s")

if __name__ == '__main__':
    main()

# ./ex05/ordinary.py ex05/ml-25m/ratings.csv