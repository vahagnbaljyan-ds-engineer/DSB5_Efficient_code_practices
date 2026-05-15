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

def get_gmails_map(emails):
    return list(map(lambda email: email if email.endswith('@gmail.com') else None, emails))

def main():
    
    num = 90_000_000
    
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    emails_multiplied = emails * 5
    
    time_loop = timeit.timeit(lambda: get_gmails_loop(emails_multiplied), globals=globals(), number=num)
    time_comp = timeit.timeit(lambda: get_gmails_comprehension(emails_multiplied), globals=globals(), number=num)
    time_map = timeit.timeit(lambda: get_gmails_map(emails_multiplied), globals=globals(), number=num)

    if time_loop <= time_comp and time_loop <= time_map:
        print("it is better to use a loop")
    elif time_comp <= time_loop and time_comp <= time_map:
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a map")

    times = [time_loop, time_comp, time_map]
    times.sort()
    print(f"{times[0]} vs {times[1]} vs {times[2]}")

    # print(get_gmails_map(emails))

if __name__ == '__main__':
    main()

# ./ex01/benchmark.py