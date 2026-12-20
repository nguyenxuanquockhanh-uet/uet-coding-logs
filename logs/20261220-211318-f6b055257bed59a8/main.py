import ast
nested_list = ast.literal_eval(input())
flat_list = []
for sublist in nested_list:
    for item in sublist:
        flat_list.append(item)

print(flat_list)