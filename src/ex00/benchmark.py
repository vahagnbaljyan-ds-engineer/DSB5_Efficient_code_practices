#!/usr/bin/env python3

import timeit

def get_gmails_loop(emails):
    result = []
    for email in emails:
        if email.endswith('@gmail.com'):
            result.append(email)
    return result

def get_gmails_comprehension(emails):
    return [email for email in emails if email.endswith('@gmail.com')]

def main():

    num = 90_000_000
    
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    emails_multiplied = emails * 5
    
    time_loop = timeit.timeit(lambda: get_gmails_loop(emails_multiplied), globals=globals(), number=num)
    time_comp = timeit.timeit(lambda: get_gmails_comprehension(emails_multiplied), globals=globals(), number=num)

    if time_comp <= time_loop:
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a loop")

    times = [time_loop, time_comp]
    times.sort()
    print(f"{times[0]} vs {times[1]}")

    # print(get_gmails_loop(emails))
    # print(get_gmails_comprehension(emails))

if __name__ == '__main__':
    main()

# ./ex00/benchmark.py