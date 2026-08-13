# Assignment: 3.  sort list of values using two nested loops and plot the time
# Felix Shyann
# 24 Feb 2026


# Question 2: 
# Write a function definition that accepts a list of values as input and sorts them in ascending
# order. You should use two nested loops to achieve this operation. If you analyze the runtime of
# such algorithm, it should be O(n2).
# In this assignment, use the running time of your implementation to create a plot for the order of
# growth of your sorting function. For this purpose, use Python’s time module to record the elapsed
# time for your function call.
# Vary the input size from N = 100 – about 10,000 and repeat the execution to record the elapsed
# time. Use the following template:
# from time import time
# start time = time( ) # record the starting time
# run sort algorithm for a different N #function call goes here
# end time = time( ) # record the ending time
# elapsed = end time − start time # compute the elapsed time
# Make sure to store the elapsed time vs input size in an appropriate data type (i.e. list, tuple,
# dictionary).
# Next, plot the elapsed time vs the input size. You can plot the data points as a scatter plot. Now
# overlay the quadratic function on top of the scatter plot from your experiment to show the
# growth of your algorithm.



'''
                                        vvvDOCSTRINGvvv
What does the function do? accepts a list of random values and sorts them in ascending order using two nested loops.
output: sorted list of values in ascending order, and a plot of the elapsed time vs input size with an overlay of the quadratic function.
Parameters: values: a list of random values to be sorted.
                
'''

#get randomm numbers
#plotting the graphs
#to measure the time
import random
import matplotlib.pyplot as plt
from time import time




def sort_list(values):
    n = len(values)
    for i in range(n):
        for j in range(i+1, n):
            if values[i] > values[j]:
                values[i], values[j] = values[j], values[i]
    return values


#time
inputSizes = list(range(100, 10001, 250))
elapsedTimes = []



for N in inputSizes:
#random list 
    test_list = [random.randint(1, N) for count in range(N)]
    
    start_time = time()
    sort_list(test_list)
    end_time = time()
    
    elapsed = end_time - start_time
    elapsedTimes.append(elapsed)
    print(f"Size of list={N}, Time={elapsed:.3f} sec")

quadraticTimes = [0.0000001 * (N**2) for N in inputSizes]

#the plot
plt.figure(figsize=(12,6))


plt.scatter(inputSizes, elapsedTimes, color='blue', label="Measured Time")

plt.plot(inputSizes, quadraticTimes, color='green', label="c * N^2", marker='o')


# axis labels
plt.xlabel("Input size N")
plt.ylabel("Elapsed Time (seconds)")
plt.title("Sort Function Runtime vs Input Size")
plt.legend()
plt.grid(True)
plt.show()
