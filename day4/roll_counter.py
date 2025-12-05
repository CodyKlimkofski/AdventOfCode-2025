class RollCounter:
    def __init__(self, rollLines):
        self.rollLines = rollLines
        self.rollAddresses = []
        self.removedRolls = 0

    def count_valid_rolls(self):
        self.rollAddresses = []  # Clear addresses at the start
        valid_rolls = 0
        for i in range(len(self.rollLines)):
            for j in range(len(self.rollLines[0])):
                if self.rollLines[i][j] == '@':
                    roll_and_neighbors = self.get_roll_and_neighbors(i, j)
                    if self.is_valid_roll(roll_and_neighbors):
                        self.rollAddresses.append((i, j))
                        valid_rolls += 1

        return valid_rolls
    
    def remove_valid_rolls(self, roll_addresses):
        for i, j in roll_addresses:
            row = list(self.rollLines[i])
            row[j] = '.'
            self.rollLines[i] = ''.join(row)
            self.removedRolls += 1

        self.rollAddresses = []

    def is_valid_roll(self, roll_and_neighbors):
        rolls = sum(row.count('@') for row in roll_and_neighbors)

        neighbor_count = rolls - 1

        if neighbor_count < 4:
            return True
        return False
    
    def get_roll_and_neighbors(self, i, j):
        roll_and_neighbors = []
        
        for di in [-1, 0, 1]:
            row = []
            for dj in [-1, 0, 1]:
                ni, nj = i + di, j + dj
                if 0 <= ni < len(self.rollLines) and 0 <= nj < len(self.rollLines[0]):
                    row.append(self.rollLines[ni][nj])
                else:
                    row.append(' ')
            roll_and_neighbors.append(''.join(row))

        return roll_and_neighbors