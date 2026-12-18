import collections
import pathlib 


DAY = 4


def parse(lines, *, debug=False):
    return DamagedBarcodes(lines)

class DamagedBarcodes:
    def __init__(self, barcodes):
        self.barcodes = barcodes
        self.attempted_patterns = list()
        self.best_patterns = list()

    def run_analysis(self, *, debug=False):
        self.find_best_patterns(debug=debug)

    def find_best_patterns(self, *, debug=False):
        self.best_patterns = [
            self.find_best_pattern(barcode, debug=debug) for barcode in self.barcodes
        ]

    @classmethod
    def find_best_pattern(cls, barcode: str, debug=False):
        unique_colours = "".join(set(barcode) - {"?"})
        if unique_colours == "":
            unique_colours = "y"
        possible_barcodes = collections.deque([barcode])
        best_pattern = barcode.replace("?", unique_colours[0])
        best_pattern_length = len(best_pattern)
        while possible_barcodes:
            considered_barcode = possible_barcodes.popleft()
            if "?" not in considered_barcode:
                test_pattern = cls.find_best_pattern_legible(
                    considered_barcode, 
                    max_length=best_pattern_length, 
                    debug=debug
                )
                if len(test_pattern) < best_pattern_length:
                    best_pattern = test_pattern
                    best_pattern_length = len(best_pattern)
                continue
            for i, char in enumerate(considered_barcode):
                if char == "?":
                    for colour in unique_colours:
                        suggestion = considered_barcode[:i] + colour + considered_barcode[i+1:]
                        if suggestion not in possible_barcodes:
                            possible_barcodes.append(suggestion)
        if debug:
            print(f"Best pattern for barcode {barcode} is {best_pattern} with length {len(best_pattern)}")
        return best_pattern

    @classmethod
    def find_best_pattern_legible(cls, barcode: str, max_length: int, debug=False):
        for pattern_length in range(1, min(max_length, len(barcode) + 1)):
            pattern = barcode[:pattern_length]
            if cls.matches(pattern, barcode, debug=debug):
                if debug:
                    print(f"Pattern {pattern} matches legible barcode {barcode}")
                return pattern
        return barcode

    @staticmethod
    def matches(pattern: str, barcode: str, debug=False):
        if (l_pattern := len(pattern)) > (l_barcode := len(barcode)):
            return False
        n_repeats = (l_barcode // l_pattern) + 1
        attempt = pattern * n_repeats
        attempt_trimmed = attempt[:l_barcode]
        return attempt_trimmed == barcode
    
    def get_answer1(self, *, debug=False):
        return sum(len(pattern) for pattern in self.best_patterns)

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
