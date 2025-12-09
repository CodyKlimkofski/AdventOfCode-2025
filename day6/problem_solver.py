from itertools import zip_longest

class ProblemSolver:
    def parse(self, problem_text):
        result_array = []
        start_substring_index = 0
        end_substring_index = 0
        problem_array = problem_text.split('\n')
        for y in range(len(problem_array[0])):
            is_column = True
            for x in range(len(problem_array)):
                if problem_array[x][y] != ' ':
                    is_column = False
            if is_column:
                end_substring_index = y
                subresult_array = []
                for line in problem_array:
                    subresult_array.append(line[start_substring_index:end_substring_index])
                result_array.append(subresult_array)
                start_substring_index = end_substring_index + 1
        subresult_array = []
        for line in problem_array:
            subresult_array.append(line[start_substring_index:])
        result_array.append(subresult_array)
        return result_array
    
    def solve_day_1(self, problem_array):
        result = 0
        for line in problem_array:
            equation_text = '~'.join(line[:-1])
            equation_text = equation_text.replace('~', line[-1])
            result += eval(equation_text)
        return result
    
    def solve_day_2(self, problem_array):
        result = 0
        for problem in problem_array:
            equation_text = ''
            numbers_and_operator = self.get_numbers_and_operator_from_column(problem)
            for i in range(len(numbers_and_operator) - 1):
                equation_text += f'{numbers_and_operator[i]} {numbers_and_operator[-1] }'
            equation_text = equation_text[:-2]
            result += eval(equation_text)
        return result
    
    def get_numbers_and_operator_from_column(self, problem):
        numbers_and_operator = []
        for y in range(len(problem[0])):
            number = ''
            for x in range(len(problem) - 1):
                number += problem[x][y]
            numbers_and_operator.append(number)
        numbers_and_operator.append(problem[-1][0])
        return numbers_and_operator