# -*- coding: utf-8 -*-
"""
Created on Fri Nov 28 13:46:08 2025

@author: Aidan
"""

import numpy as np
from matplotlib import pyplot as plt

degree_max = 5

def calculate_coefficients(n, length):
    #convert n to binary. 
    #Then each bit represents a coefficient in a degree n polynomial
    #switch zeros to -1
    output = []
    if (n > 0):
        p = int(np.log2(n))
        
        while (p >= 0):
            if (n > p):
                n = n - int(np.power(2, p))
                output.append(1)
            else:
                output.append(-1)
            
            p -= 1
            
    while(len(output) < length):
        output = [-1] + output
    
    return output
        


def solve_polynomials(n):
    output = []
    for k in range(int(np.power(2, n+1))):
        coef = calculate_coefficients(k, n+1)
        soln = np.roots(coef)
        output.append(soln)
    
    return output


def make_plot(n):
    for coef in solve_polynomials(n):
        x = []
        y = []
        for i in coef:
            x.append(np.real(i))
            y.append(np.imag(i))
        plt.scatter(x, y)
            
    plt.show()
    





















































