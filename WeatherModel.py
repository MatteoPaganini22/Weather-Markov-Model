#Welcome to my Weather Model
#This is a dynamical system model which uses a probability matrix
#This model is stolen from a youtube Differential Equations playlist by Steve Brunton 

import numpy as np
import matplotlib.pyplot as plt

#Each column vector represents the probability of the weather given an initial vector.
#The first vector correspond to the probability of a recurring rainy day, the second for nice,
# and the third for cloudy


A = np.array([[0.5, 0.5, 0.25],
            [0.25, 0, 0.25],
            [0.25, 0.5, 0.5]]) #this is called a probability transition matrix because the rows sum to 1.

print(A)

#xtoday represents the weather today (this is fact, not an estimate)
#1,0,0 represents rainy, 0,1,0 represents nice, and 0,0,1 represents cloudy

xtoday = np.array([[0], [1], [0]]) #initial state vector (notated this way to make sure its a column vector)
#so today is a rainy day.
print(xtoday)

print(A@xtoday) #the matrix multiplication of the probability matrix and the current state vector

for k in range(15):
    xtomorrow = A@xtoday
    print(k)
    print(xtomorrow)
    xtoday = xtomorrow

#Notice that within 5 or 6 iterations, the vector converges to a steady state. 
#Also notice from changing the initial vector, the system converges to the same steady state.
#That is the vector, [0.4, 0.2, 0.4]. 

#Now lets make an array that holds each column as it occurs.

the_weather = np.zeros((3, 21)) #a 3x21 array of zeros

xtoday = np.array([[0], [1], [0]]) #reset the initial state vector to today being a rainy day
the_weather[:, 0] = xtoday[:, 0] #pulls the first instance of the weather into the first column of the array

for k in range(20):
    xtomorrow = A@xtoday
    the_weather[:, k+1] = xtomorrow[:, 0]
    xtoday = xtomorrow

#Lets plot this
plt.plot(the_weather.T) #the .T transposes the array so that the columns become rows and vice versa
plt.grid(True)
plt.title("Weather Model")
plt.xlabel("Days")
plt.ylabel("Probability")
plt.show()







