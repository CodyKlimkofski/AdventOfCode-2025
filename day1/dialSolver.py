class DialSolver:
    def __init__(self, instructions):
        self.instructions = instructions
        self.position = 50
        self.number_of_zeroes = 0

    def process_instructions_day1(self):
        for instruction in self.instructions:
            rotation = self.get_rotational_value(instruction)
            self.rotate_dial(rotation)
            if self.position == 0:
                self.number_of_zeroes += 1
            
            answer = self.number_of_zeroes

        self.number_of_zeroes = 0
        self.position = 50
        return answer

    def process_instructions_day2(self):
        for instruction in self.instructions:
            rotation = self.get_rotational_value(instruction)
            self.number_of_zeroes += self.count_intermediary_zeroes(rotation)
            self.rotate_dial(rotation)

        answer = self.number_of_zeroes
        self.number_of_zeroes = 0
        self.position = 50
        return answer

    def get_rotational_value(self, instruction):
        if instruction[0] == 'L':
            return -int(instruction[1:])
        else:
            return int(instruction[1:])

    def rotate_dial(self, rotation):
        self.position = abs((self.position + rotation) % 100)

    def count_intermediary_zeroes(self, rotation):
        if rotation > 0:
            zeroes = (self.position + rotation) // 100 - self.position // 100
        elif rotation < 0:
            zeroes = (self.position - 1) // 100 - (self.position + rotation - 1) // 100
        else:
            zeroes = 0

        return zeroes