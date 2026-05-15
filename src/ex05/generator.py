#!/usr/bin/env python3

import sys
import resource

def read_line_by_line(filepath):
    with open(filepath, 'r') as f:
        for line in f:
            yield line

def main():
    if len(sys.argv) != 2:
        raise Exception("Usage: ./generator.py <filepath>")
    
    usage_start = resource.getrusage(resource.RUSAGE_SELF)
    
    for line in read_line_by_line(sys.argv[1]):
        pass
    
    usage_end = resource.getrusage(resource.RUSAGE_SELF)
    
    memory_gb = usage_end.ru_maxrss / 1024 / 1024
    cpu_time = (usage_end.ru_utime + usage_end.ru_stime) - (usage_start.ru_utime + usage_start.ru_stime)
    
    print(f"Peak Memory Usage = {memory_gb:.3f} GB")
    print(f"User Mode Time + System Mode Time = {cpu_time:.2f}s")

if __name__ == '__main__':
    main()

# ./ex05/generator.py ex05/ml-25m/ratings.csv