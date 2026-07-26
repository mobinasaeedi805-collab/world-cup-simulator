#untils.py

#______________________________________
#Student: Mobina Saeidi
#Student ID: 404130763
#Project Title: World cup simulator 2026
#Delivery Date: 4 / 5 / 1405
#______________________________________



"""utility functions for the World Cup Simulator.
Provides Poisson random number generation for goal scoring simulation.
supports NumPy for faster performance with fallback method."""


import random                             # to generate random numbers


#use numpy (for 1000 times)
try:
    import numpy as np
    NUMPY_AVAILABLE = True                 # NUMPY_AVAILABLE is a flag to know have numpy or no
except ImportError:
    NUMPY_AVAILABLE = False                # if dont have numpy

def poisson_random(lam):                   # the function to generate random number
    """poisson random number generator"""
    lam = max(0.0 , float(lam))            #lam is not negetive


    if NUMPY_AVAILABLE:
        return int(np.random.poisson(lam=lam))

    #fallback method
    if lam == 0:
        return 0 
    
    l = pow(2.718281828, -lam)
    k = 0                              # counter of the goals
    p = 1.0                            # the random number between 0 to 1

    while p > l:                       # * by random number
        k += 1
        p *= random.random()

    return k - 1                      # return the number of goals