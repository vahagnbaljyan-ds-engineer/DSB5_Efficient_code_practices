#!/usr/bin/env python3

import timeit
import sys
from functools
import reduce

def get_email_loop(emails):
    result = []
    for email in emails:
        if email.endswith('@gmail.com'):
            result.append(email)
    return result

def get_email_comprehension(emails):
    return [email for email in emails if email.endswith('@gmail.com')]

def get_email_map(emails):
    return list(map(lambda email: email if email.endswith('@gmail.com') else None, emails))

def get_email_filter(emails):
    return list(filter(lambda email: email.endswith('@gmail.com'), emails))

def main():
    if len(sys.argv) != 3:
        raise Exception('Неверное количество входных данных')
    
    func_name = sys.argv[1]
    number = int(sys.argv[2])
    
    functions = {
        'loop': get_email_loop,
        'comprehension': get_email_comprehension,
        'map': get_email_map,
        'filter': get_email_filter
    }
    
    if func_name not in functions:
        raise Exception('Неверное название функции')
    
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    emails_multiplied = emails * 5

    # print(get_email_loop(emails))
    # print(get_email_comprehension(emails))
    # print(get_email_filter(emails))
        
    time_taken = timeit.timeit(lambda: functions[func_name](emails_multiplied), number=number)
    print(time_taken)

if __name__ == '__main__':
    main()

# ./ex02/benchmark.py loop 90000
# ./ex02/benchmark.py comprehension 90000
# ./ex02/benchmark.py map 90000
# ./ex02/benchmark.py filter 90000