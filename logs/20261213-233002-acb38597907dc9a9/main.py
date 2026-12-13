import ast
d = ast.literal_eval(input().strip())
k = int(input().strip())
new_d = {key: val for key, val in d.items() if val > k}
print(new_d)