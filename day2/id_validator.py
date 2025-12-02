class idValidator:
    def __init__ (self, ids):
        self.id_ranges = ids.strip().split(',')
        self.invalidIdSumPart1 = 0
        self.invalidIdSumPart2 = 0

    def get_invalid_id_sum(self):
        for idCombination in self.id_ranges:
            idSplit = idCombination.strip().split('-')
            for i in range(int(idSplit[0]), int(idSplit[1]) + 1):
                if self.is_invalid_part_1(str(i)):
                    self.invalidIdSumPart1 += i
                if self.is_invalid_part_2(str(i)):
                    self.invalidIdSumPart2 += i

        answer = []
        answer.append(self.invalidIdSumPart1)
        answer.append(self.invalidIdSumPart2)

        return answer
    
    def is_invalid_part_1(self, id):
        if id[0] == '0':
            return True

        if len(id) <= 1 or len(id) % 2 == 1:
            return False

        n = len(id)
        first_half = id[:n//2]
        second_half = id[n//2:]

        return first_half == second_half
    
    def is_invalid_part_2(self, id):
        if id[0] == '0':
            return True

        for pattern_length in range(1, len(id) // 2 + 1):
            pattern = id[:pattern_length]

            if len(id) % pattern_length == 0:
                repetitions = len(id) // pattern_length

                if repetitions >= 2 and pattern * repetitions == id:
                    return True

        return False
    