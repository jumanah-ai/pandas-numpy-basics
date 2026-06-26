
import pandas as pd
import numpy as np

arr = np.array([1, 2, 3, 4])
print(arr + 10)



s = pd.Series([1, 2, 3, 4])
print(s)#1D



data = {
    'name': ['bob', 'ali', 'sara'],
    'age': [20, 25, 30]
}
df = pd.DataFrame(data)
df['age_plus_10'] = df['age']+10
print(df)#2D
'''
Python Review (short but important)

Lists, Tuples, Dictionaries

Loops

Functions

Mutable vs Immutable
'''
'''

NumPy arrays
Broadcasting
pandas Series
pandas DataFrame
.loc / .iloc
Adding rows & columns
Concatenation
Reading CSV / JSON

'''