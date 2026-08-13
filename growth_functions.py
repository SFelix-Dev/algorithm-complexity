# Assignment: 3.  plot the seven plus 1 functions, using matplotlib.
# Felix Shyann
# 24 Feb 2026

# Question 1: Plot each function separately and then overlay them. The x axis should be labeled as n (Number
#of inputs), and the y- axis is the F(n). The number and size of inputs should be the same for each
#function. Try to re-create the following plot (n3 is missing but you should have it):

import math
import matplotlib.pyplot as plt


inputs = list(range(1, 16))  


#all the funcs Seven + 1
constant = [1 for i in inputs]
linear = inputs
log_n = [math.log(i) for i in inputs]
n_log_n = [i * math.log(i) for i in inputs]
n_squared = [i**2 for i in inputs]
n_cubed = [i**3 for i in inputs]
two_power_n = [2**i for i in inputs]
factorial = [math.factorial(i) if i <= 7 else None for i in inputs]  

functions = [
    ("1", constant),
    ("n", linear),
    ("log n", log_n),
    ("n log n", n_log_n),
    ("n^2", n_squared),
    ("n^3", n_cubed),
    ("2^n", two_power_n),
    ("n!", factorial)
]

#overlayed functions
plt.figure(figsize=(10,6))
for name, func in functions:
    plt.plot(inputs, func, marker='o', label=name)

#Axis labels and title
plt.xlabel("n (Number of inputs)")
plt.ylabel("F(n)")
plt.title("All Functions Overlay")

plt.yscale("log")  
plt.grid(True)
plt.legend()
plt.show()


# seperate functions in different graphs
for name, func in functions:
    plt.figure()
    plt.plot(inputs, func, marker='o')
    plt.title(name)
    plt.xlabel("n")
    plt.ylabel("F(n)")
    plt.grid(True)
    plt.show()
