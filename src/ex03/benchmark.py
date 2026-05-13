#!/usr/bin/env python3

import sys
import timeit
from functools import reduce

def sum_squares_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total

def sum_squares_reduce(n):
    return reduce(lambda accum, i: accum + i * i, range(1, n + 1), 0)

def main():
    if len(sys.argv) != 4:
        raise Exception("Неверное количество входных данных")
    
    func_name = sys.argv[1]
    number = int(sys.argv[2])
    n = int(sys.argv[3])
    
    functions = {
        'loop': sum_squares_loop,
        'reduce': sum_squares_reduce
    }
    
    # print(sum_squares_loop(n))
    # print(sum_squares_reduce(n))

    if func_name not in functions:
        raise Exception("Неверное название функции")
    
    func = functions[func_name]
    time_taken = timeit.timeit(lambda: func(n), number=number)
    print(time_taken)

if __name__ == '__main__':
    main()

# ./ex03/benchmark.py loop 90000 5
# ./ex03/benchmark.py reduce 90000 5 
# ./ex03/benchmark.py unknown 90000 5