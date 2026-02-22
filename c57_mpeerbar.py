import matplotlib.pyplot as plt

x = [1,2,3,4,5,6]
y = [95,90,80,87,91,85]
error1 = [1,2,1,0.5,2,1]
error2 = [0.3,0.1,0.3,0.5,0.2,0.4]

# Bar Chart
plt.errorbar(x,y,yerr=error1,fmt='o',color="red")         # Show Error at Y-Axis(Vertical Error)
plt.errorbar(x,y,xerr=error2,fmt='o',ecolor="blue")       # Show Error at X-Axis(Horizontal Error)


plt.title("Error Bar")
plt.xlabel("X - Axis")
plt.ylabel("Y - Axis")

plt.show()