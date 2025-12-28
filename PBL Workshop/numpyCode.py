import numpy as np

data = [10, 20, 30, 40, 50]

meanVal = np.mean(data)
print("Mean: ", meanVal)

medianVal = np.median(data)
print("Median: ", medianVal)

stdDev = np.std(data)
print("Standard Deviation: ", stdDev)

arr = np.array([0, np.pi/4, np.pi/2])

resSin = np.sin(arr)
resCos = np.cos(arr)
resExp = np.exp(arr)

print("Sine: ", resSin)
print("Cosine: ", resCos)
print("Exp: ", resExp)

twoDArr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print(twoDArr ** 2)