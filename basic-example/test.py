#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'reverse_words_order_and_swap_cases' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING sentence as parameter.
#

def reverse_words_order_and_swap_cases(sentence):
    # Write your code here
    kata = ' '.join(sentence.split()[::-1])
    
    ns = ''
    cu = 0
    cl = 0
    cs = 0
    
    for ch in kata:
        if ch.isupper():
            cu += 1
            ns += ch.lower()
        elif ch.islower:
            cl += 1
            ns += ch.upper()
        elif ch.isspace():
            cs += 1
            ns += ch
    
    return ns
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    sentence = input()

    result = reverse_words_order_and_swap_cases(sentence)

    fptr.write(result + '\n')

    fptr.close()
