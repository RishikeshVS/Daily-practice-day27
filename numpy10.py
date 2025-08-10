import numpy as np

string_array=np.array(["apple","banana","cherry"])
print(string_array)
print(string_array[0])      # apple
print(string_array[1])      # banana
string_array[1]="orange"
print(string_array)         # ['apple' 'orange' 'cherry']


