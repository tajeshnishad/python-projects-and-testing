import matplotlib.pyplot as plt 

input_values = [1,2,3,4,5,0]
squares = [1,4,9,16,25,0]

print(plt.style.available)

plt.style.use("Solarize_Light2")

fig, ax = plt.subplots()
plt.plot(input_values,squares, linewidth = 3)


plt.show()