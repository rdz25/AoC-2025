class Puzzle:
    def __init__(self, filename, start=50):
        self.instructions = self.loadInstructions(filename)
        self.start = start

    def loadInstructions(self, filename):
        instructions = []
        with open(filename) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                direction = line[0]
                distance = int(line[1:])
                if direction == 'L':
                    instructions.append(-distance)
                else:
                    instructions.append(distance)
        return instructions

    def get_part_one(self):
        position = self.start
        count = 0
        for i in self.instructions:
            position = (position + i) % 100
            if position == 0:
                count += 1
        return count

    def get_part_two(self):
        position = self.start
        count = 0
        for i in self.instructions:
            dist = abs(i)
            if i > 0:
                # Right: clicks to next 0
                first_hit = 100 - position
            elif i < 0:
                # Left: clicks to next 0
                first_hit = position if position > 0 else 100
            else:
                first_hit = float('inf')
            
            if dist >= first_hit:
                count += 1 + (dist - first_hit) // 100
            
            position = (position + i) % 100
        return count

if __name__ == "__main__":
    import sys
    import os
    
    # Allow running from project root or Day1 dir
    input_file = 'input.txt'
    if not os.path.exists(input_file):
        input_file = os.path.join('AoC-2025', 'Day1', 'input.txt')
        
    if os.path.exists(input_file):
        a = Puzzle(input_file, 50)
        print(f'Part One: {a.get_part_one()}')
        print(f'Part Two: {a.get_part_two()}')
    else:
        print(f"Error: Could not find {input_file}")


