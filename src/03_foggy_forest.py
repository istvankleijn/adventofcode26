import pathlib 


DAY = 3


def parse(lines, *, debug=False):
    return Forest(lines)

class Forest:
    def __init__(self, grid):
        self.grid = grid
        self.M = len(grid)
        self.N = len(grid[0]) if self.M > 0 else 0
        self.trees = set()
        self.squares = set()

    def find_trees(self, *, debug=False):
        for i, row in enumerate(self.grid):
            for j, column in enumerate(row):
                if column == "#":
                    self.trees.add((i, j))
        if debug:
            print(f"Found {len(self.trees)} trees: {self.trees}")

    def find_squares(self, *, debug=False):
        for i, j in self.trees:
            for n in range(1, self.N - i):
                if (i + n, j) in self.trees and (i, j + n) in self.trees and (i + n, j + n) in self.trees:
                    square = frozenset({(i, j), (i + n, j), (i, j + n), (i + n, j + n)})
                    self.squares.add(square)
        if debug:
            print(f"Found {len(self.squares)} squares: {self.squares}")

    def run_analysis(self, *, debug=False):
        self.find_trees(debug=debug)
        self.find_squares(debug=debug)

    def get_answer1(self, *, debug=False):
        return len(self.squares)

    def get_answer2(self, *, debug=False):
        return None
    
    def get_answers(self, *, debug=False):
        answer1 = self.get_answer1(debug=debug)
        answer2 = self.get_answer2(debug=debug)
        return answer1, answer2


def read_tests(*, debug=False):
    file = pathlib.Path("tests") / f"{DAY:02}.txt"
    tests = list()
    with open(file, "r") as handle:
        test = str()
        while (line := handle.readline()):
            if line == "\n":
                tests.append(test)
                test = str()
                continue
            test += line
    return tests

def read_data(day: int):
    file = pathlib.Path("data") / f"{day:02}.txt"
    with open(file, "r") as handle:
        lines = handle.readlines()
    return(lines)

def process(lines, *, debug=False):
    object = parse(lines, debug=debug)
    object.run_analysis(debug=debug)
    answer1, answer2 = object.get_answers(debug=debug)
    print(f"Answer 1: {answer1}\nAnswer 2: {answer2}")
    return answer1, answer2

def test(*, debug=True):
    print(f"Running tests for day {DAY}")
    tests = read_tests(debug=debug)
    if debug:
        print(f"Read {len(tests)} tests")
    for test_input in tests:
        print(f"Running test:\n{test_input}")
        lines = test_input.splitlines()
        process(lines, debug=debug)

if __name__ == "__main__":
    test()
    print(f"Running main analysis for day {DAY}")
    lines = read_data(DAY)
    process(lines, debug=False)
