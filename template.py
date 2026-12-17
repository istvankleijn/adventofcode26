import pathlib 


DAY = 0


def parse(lines, *, debug=False):
    return Object()

class Object:
    def __init__(self):
        pass
    
    def run_analysis(self, *, debug=False):
        pass
    
    def get_answer1(self, *, debug=False):
        return None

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
