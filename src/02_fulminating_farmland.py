import collections
import pathlib 


DAY = 2

test_input = """
obbvb
roygbv
vbgyor
vvvvvv
rybryb
vrvbvg
groovyyoyo
roygbvroygbvroygbv
""".strip()


def read_file(day: int):
    file = pathlib.Path("data") / f"{day:02}.txt"
    with open(file, "r") as handle:
        lines = handle.readlines()
    return(lines)

def parse(lines, *, debug=False):
    instructions="".join(line.strip() for line in lines)
    return Robot(instructions)

class Waypoints:
    def __init__(self, pattern):
        self.pattern = pattern
        self.n = len(pattern)

    def __getitem__(self, index):
        return self.pattern[index % self.n]

class Robot:
    def __init__(self, instructions, waypoints_pattern="roygbv"):
        self.instructions = instructions
        self.waypoints = Waypoints(waypoints_pattern)
        self.location = 0
        self.distance_traveled = 0

    def follow_instructions(self, *, debug=False):
        for instruction in list(self.instructions):
            next_location = str.find(self.waypoints.pattern, instruction)
            if next_location == self.location:
                distance = self.waypoints.n
            else:
                distance = (next_location - self.location) % self.waypoints.n
            if debug:
                print(f"robot travels distance {distance} to next {instruction} waypoint")
            self.distance_traveled += distance
            self.location = next_location

    def rearranged_instructions(self, *, debug=False):
        count_instructions = collections.Counter(self.instructions)
        new_instructions = str()
        for location in self.waypoints.pattern[0] + self.waypoints.pattern[:0:-1]:
            new_instructions += location * count_instructions[location]
        if debug:
            print(f"rearranged instructions: {new_instructions}")
        return(new_instructions)

    def run_analysis(self, *, debug=False):
        self.follow_instructions(debug=debug)
        new_instructions = self.rearranged_instructions(debug=debug)
        hypothetical_robot = Robot(new_instructions, waypoints_pattern=self.waypoints.pattern)
        hypothetical_robot.follow_instructions(debug=debug)
        self.hypothetical_distance_traveled = hypothetical_robot.distance_traveled

    def get_answer1(self, *, debug=False):
        return self.distance_traveled

    def get_answer2(self, *, debug=False):
        return self.hypothetical_distance_traveled
    
    def get_answers(self, *, debug=False):
        answer1 = self.get_answer1(debug=debug)
        answer2 = self.get_answer2(debug=debug)
        return answer1, answer2


def test():
    lines = test_input.splitlines()
    for line in lines:
        robot = parse([line], debug=True)
        print(f"Test case: {line}")
        robot.run_analysis(debug=True)
        test1, test2 = robot.get_answers(debug=True)
        print(f"Test 1: {test1}\nTest 2: {test2}")

if __name__ == "__main__":
    test()
    lines = read_file(DAY)
    object = parse(lines)
    object.run_analysis()
    answer1, answer2 = object.get_answers()
    print(f"Answer 1: {answer1}\nAnswer 2: {answer2}")
