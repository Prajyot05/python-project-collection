import pandas as pd

df = pd.read_csv('employee.csv')

print("Employee Salary Data: ")
print(df)

average_age = df['Age'].mean()
print('\nAverage Age: ', average_age)

print('\nLiabilities:')
print(df[(df['Salary'] < 0) & (df['Field'] == 'Engineering')])