class BeamCalculator:

    def calculate_splitting(self, line, line_above):
        line_list = list(line)
        for char_index in range(len(line_above)):
            if line_above[char_index] == '|' and line[char_index] == '^':
                line_list[char_index - 1] = '|'
                line_list[char_index + 1] = '|'
            elif line_above[char_index] == '|' or line_above[char_index] == 'S':
                line_list[char_index] = '|'
        return ''.join(line_list)
    
    def calculate_beam_map(self, input_lines):
        beam_map = [input_lines[0]]
        for i in range(1, len(input_lines)):
            beam_map.append(
                self.calculate_splitting(
                    input_lines[i], beam_map[i - 1]
                )
            )

        return beam_map
    
    def count_beam_splits(self, beam_map):
        count = 0
        for i in range(1, len(beam_map)):
            for j in range(len(beam_map[i])):
                if beam_map[i][j] == '^' and beam_map[i - 1][j] == '|':
                    count += 1
        return count

    def count_timelines(self, input_lines):
        from collections import defaultdict

        s_col = input_lines[0].index('S')
        timeline_counts = defaultdict(int)
        timeline_counts[s_col] = 1

        for row_idx in range(1, len(input_lines)):
            row = input_lines[row_idx]
            new_counts = defaultdict(int)

            for col, count in timeline_counts.items():
                if row[col] == '^':
                    new_counts[col - 1] += count
                    new_counts[col + 1] += count
                else:
                    new_counts[col] += count

            timeline_counts = new_counts

        return sum(timeline_counts.values())