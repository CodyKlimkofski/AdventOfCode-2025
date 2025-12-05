from roll_counter import RollCounter

input = open('day4/input.txt').read().splitlines()

roll_counter = RollCounter(input)
print(roll_counter.count_valid_rolls())

while (True):
    valid_rolls = roll_counter.count_valid_rolls()
    if valid_rolls == 0:
        break
    roll_counter.remove_valid_rolls(roll_counter.rollAddresses)

print(roll_counter.removedRolls)