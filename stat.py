import matplotlib.pyplot as plt
import numpy as np

mylistx = []
mylisty = []

while True:
    x = input("Enter X number (or type 'y' to switch to Y): ")

    if x.lower() == "y":
        break
    else:
        try:
            mylistx.append(int(x))
            print("X list:", mylistx)
        except ValueError:
            print("Invalid input")

while True:
    y = input("Enter Y number (or type 'done' to finish): ")

    if y.lower() == "done":
        type = input("enter bar type: plot,scatter,bars")
        if type == "plot":
           xpoints = np.array(mylistx)   
           ypoints = np.array(mylisty)   
           plt.plot(xpoints, ypoints, marker='o')
           plt.show()
           break     
        elif type == "scatter":
         x = np.array(mylistx)
         y = np.array(mylisty)
         plt.scatter(x, y)
         plt.show()    
         break            
        elif type == "bars":
         x = np.array(mylistx)
         y = np.array(mylisty)
         plt.bar(x,y)
         plt.show()
         break
    else:
        try:
            mylisty.append(int(y))
            print("Y list:", mylisty)
        except ValueError:
            print("Invalid input")
