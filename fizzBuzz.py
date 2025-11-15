#!/bin/python3

import math
import os
import random
import re
import sy
#
# Complete the 'fizzBuzz' function below.
#
# The function accepts INTEGER n as parameter.
#
n=15
i=1
def fizzBuzz(n):
    # Write your code here
    # print(n)    
    for i in range(1,n+1):
        if i%3==0 and i%5==0:
            print("FizzBuzz")        
        elif i%3!=0 and i%3!=0:
            print(i)
        elif (i%3) == 0:
            print("Fizz")
        elif (i%5) == 0:
            print("Buzz")
        elif i%3==0 and i%5==0:
            print("FizzBuzz")
    

if __name__ == '__main__':
    n = int(input().strip())

    fizzBuzz(n)
