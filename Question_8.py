# A list with duplicate values
data_list = [10, 20, 10, 30, 40, 20, 50, 30]

# 1. Convert the list to a set to remove duplicates
unique_set = set(data_list)

# 2. Convert the set back into a list
unique_list = list(unique_set)

print(f"Original List: {data_list}")
print(f"List after removing duplicates: {unique_list}")
