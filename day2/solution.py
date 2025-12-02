from id_validator import idValidator

fileContents = open('day2/input.txt', 'r').read()

validator = idValidator(fileContents)
results = validator.get_invalid_id_sum()
print("Solution for part 1: ", results[0])
print("Solution for part 2: ", results[1])