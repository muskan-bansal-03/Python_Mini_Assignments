nested = [[1,2],[3,4],[5,6]]

flat = [i for sub in nested for i in sub]
print(flat)
