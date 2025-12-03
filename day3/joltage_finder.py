class JoltageFinder:
    def find_highest_joltage_part_1(self, bank):
        highest_joltage = 0
        for i in range(len(bank)):
            for j in range(i + 1, len(bank)):
                if int(bank[i] + bank[j]) > highest_joltage:
                    highest_joltage = int(bank[i] + bank[j])

        return highest_joltage
    
    def find_highest_joltage_part_2(self, bank):
        joltage_length = 12
        bank_length = len(bank)
        result = []
        start = 0

        for i in range(joltage_length):
            max_digit = '0'
            max_pos = start
            end_pos = bank_length - joltage_length + i

            for j in range(start, end_pos + 1):
                if bank[j] > max_digit:
                    max_digit = bank[j]
                    max_pos = j

            result.append(max_digit)
            start = max_pos + 1

        return int(''.join(result))
